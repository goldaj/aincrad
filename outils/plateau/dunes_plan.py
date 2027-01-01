"""Lecture des plans de tour de l'atlas et préparation des maillages hors Blender."""
from argparse import ArgumentParser
from itertools import pairwise
from math import sin, tau
import json
from pathlib import Path
from tours_plan import convertir, enveloppe, registre as registre_tour

RACINE = Path(__file__).resolve().parents[2]
PALETTES = (
    ("b28a62","ffbf67","a96632"),
    ("d6b694","ffe59f","996146"),
    ("6e8193","82deed","87b3ac"),
    ("a7987c","ffe6b7","608d90"),
    ("b58470","ffa466","ca8343"),
    ("898796","87cceb","794935"),
    ("5b7999","8eeaff","d9a25c"),
    ("7788a0","b7edfe","d1b988"),
    ("627381","ffb969","8eaeaf"),
    ("637991","afe3ff","a59678"),
)




def registre(liste):
    return registre_tour(liste,"aincrad.dunes/1")


def plans(carte,parvis):
    source = json.loads((carte/"donnees/interieurs.json").read_text(encoding="utf-8-sig"))
    liste = list(source["interiors"].values())
    niveaux = sorted((b for b in liste if b["key"].startswith("tour-")),key=lambda b:b["level"])
    if [v["level"] for v in niveaux]!=list(range(1,11)) or niveaux[-1]["chambre"]!="etoile":
        raise ValueError("Édition de la tour du désert modifiée")
    for a,b in pairwise(niveaux):
        if a["spine"][-1]!=b["spine"][0] or a["next"]!=b["key"] or b["prev"]!=a["key"]:
            raise ValueError(f"{a['key']} et {b['key']} · jonction rompue")
    if niveaux[-1]["spine"][-1]!=[3360.,2720.,100.]:
        raise ValueError("Aplomb du 007 à reprendre")
    return [convertir(b,13.,parvis,"dunes",palette,titre="Tour du désert") for b,palette in zip(niveaux,PALETTES,strict=True)]


def preparer(carte,parvis):
    niveaux = plans(carte,parvis)
    spec = json.loads((carte/"tour.json").read_text(encoding="utf-8-sig"))
    if spec["facettes"]!=5 or spec["hauteur"]!=100 or len(spec["niveaux"])!=len(niveaux):
        raise ValueError("Revoir les dimensions du fût du désert")
    # La diagonale de 50 m est celle du pentagone intérieur (C279).
    # Le fût extérieur de la carte emploie le diamètre arrondi à 52,60 m.
    rayon = 25./sin(tau/5)
    puits={4:[((0,-11),1.706),((0,7),1.952)]}
    return [enveloppe(d,rayon,spec["facettes"],entree=d is niveaux[0],
                      chambre=d is niveaux[-1],soupiraux=puits.get(d["numero"],()))
            for d in niveaux]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("sortie",type=Path)
    parser.add_argument("--parvis",type=int,default=707)
    parser.add_argument("--carte",type=Path,default=RACINE/"docs/cartes/006-v1")
    args = parser.parse_args()
    donnees = preparer(args.carte,args.parvis)
    args.sortie.parent.mkdir(parents=True,exist_ok=True)
    args.sortie.write_text(json.dumps(donnees,ensure_ascii=False,separators=(",",":"),allow_nan=False)+"\n",
                          encoding="utf-8",newline="\n")
    print(len(donnees),"dessins,",
          sum(len(t["plan"]["annexes"]) for t in donnees),"embranchements,",
          sum(t["plan"]["spirale"]["marches"] for t in donnees),"marches")


if __name__=="__main__":
    main()
