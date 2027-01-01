"""Publier dans un fichier de travail les trajets cotés des contrôles Python.

Le banc Godot les rejoue dans les deux sens. Aucun parcours n'est proposé
dans l'interface et aucune liste de test n'entre dans le jeu distribué.
"""
import argparse
import json
from math import dist, isfinite
from pathlib import Path


def ajouter(carnet, nom, trace, origine=(0., 0., 0.)):
    if nom in carnet or not nom.isidentifier() or len(trace) < 2:
        raise ValueError(f"Nom en double ou trajet incomplet pour {nom}")
    points = []
    for q in trace:
        p = [round(float(a+b), 5) for a,b in zip(origine,q,strict=True)]
        if len(p) != 3 or not all(isfinite(a) for a in p):
            raise ValueError(f"Coordonnées de {nom}")
        if points and dist(p[::2],points[-1][::2]) < .02:
            if abs(p[1]-points[-1][1]) > .05:
                raise ValueError(f"Saut vertical dans {nom}")
            continue
        points.append(p)
    if len(points)<2:
        raise ValueError(f"Trajet vide pour {nom}")
    carnet[nom] = points


def consigner(chemin, rang, carnet):
    if not carnet or rang not in range(1,101):
        raise ValueError("Étage ou sélection vide")
    doc = {"format":"aincrad.trajets/1","plateau":rang,"trajets":carnet}
    chemin.write_text(json.dumps(doc,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",
                       encoding="utf-8",newline="\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sortie", type=Path)
    parser.add_argument("--galey", action="store_true")
    parser.add_argument("--jardins", action="store_true")
    parser.add_argument("--galeries", nargs="+", type=int)
    args = parser.parse_args()
    traces = {}
    if args.galey:
        from stachion_galey_controle import ORIGINE, trajets
        for cle, ligne in trajets().items():
            ajouter(traces, "galey_"+cle, ligne, ORIGINE)
    if args.jardins:
        from stachion_jardins_controle import trajets as jardins
        for cle, ligne in jardins().items():
            ajouter(traces, "jardin_"+cle, ligne)
    if args.galeries:
        from galeries_plan import axes
        fichier = Path(__file__).resolve().parents[2]/"jeu/monde/stachion.json"
        lignes = axes(json.loads(fichier.read_bytes())["voies"])
        for voie in args.galeries:
            ajouter(traces, "galerie_"+str(voie), lignes[voie])
    consigner(args.sortie, 6, traces)
    print(len(traces), "trajets et", sum(map(len,traces.values())), "points cotés")


if __name__ == "__main__":
    main()
