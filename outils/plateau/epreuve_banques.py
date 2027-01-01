"""Itérer sur un choix de banques avant de refaire la scène éditable complète.

Dans Blender, -- DOSSIER_NEUF tour20 ou -- DOSSIER_NEUF grotte medai.
Hors Blender, DOSSIER_NEUF --verifier compare l'essai à la livraison complète.
Le dossier d'essai ne contient ni scène partielle ni catalogue substituable.
"""

import argparse
import json
from pathlib import Path
import sys

ICI = Path(__file__).resolve().parent
ROOT = ICI.parents[1]
sys.path.insert(0, str(ICI))


def lire(path):
    return json.loads(path.read_text(encoding="utf-8"))


def verifier(sortie, jeu):
    """Refuser une différence de géométrie ou une évolution du plan d'un lieu."""
    trace = lire(sortie / "epreuve.json")
    scene = trace["scene"]
    from filecmp import cmp
    import re

    if not re.fullmatch(r"[a-z0-9_]+", scene) or not trace["banques"]:
        raise ValueError("Épreuve incomplète")
    monde = lire(jeu / "monde" / (scene + ".json"))[trace["registre"]]
    for cle, morceau in trace["banques"].items():
        if not re.fullmatch(r"[a-z0-9_]+", cle):
            raise ValueError(f"Nom de banque invalide {cle}")
        nom = Path("art") / scene / (cle + ".glb")
        if not cmp(sortie / "jeu" / nom, jeu / nom, shallow=False):
            raise ValueError(f"Banque différente après reconstruction de la scène · {nom}")
        if monde[morceau["plan"]] != morceau["donnees"]:
            raise ValueError(f"Description différente après reconstruction · {cle}")
    compte = len(trace["banques"])
    sujet = "banque et description identiques" if compte == 1 else "banques et descriptions identiques"
    print(f"{scene} · {compte} {sujet}")


def eprouver(sortie, ateliers, selection):
    """Chaque entrée fournit le nom, le plan et une fabrique sans état partagé."""
    import bpy
    from ensembles_blender import REGISTRE, dossier_scene, exporter, preparer

    if not selection or len(set(selection)) != len(selection):
        raise ValueError("Donner les banques voulues une seule fois")
    essais = [(nom, cle, pieces) for nom, cle, pieces in ateliers if set(selection) <= pieces.keys()]
    if len(essais) != 1:
        raise ValueError("Choisir des banques d'une seule scène parmi " + str([list(a[2]) for a in ateliers]))
    if sortie.is_relative_to(ROOT) or sortie.exists():
        raise ValueError("Choisir un nouveau dossier d'essai hors du dépôt")
    nom, registre, pieces = essais[0]
    scene = dossier_scene(nom, selection)
    sortie.mkdir(parents=True)
    mat = preparer()
    lots, demandes = {}, {}
    for cle in selection:
        plan, construire = pieces[cle]
        objets, donnees = construire()
        objets = [o.finir(mat) for o in objets if o.faces]
        lots[cle] = [[o.name, *o.location, *o.rotation_euler] for o in objets]
        demandes[cle] = dict(plan=plan, donnees=donnees)
    bpy.context.scene[REGISTRE] = json.dumps([nom, lots, []], ensure_ascii=False)
    exporter(sortie)
    trace = dict(scene=scene, registre=registre, banques=demandes)
    (sortie / "epreuve.json").write_text(json.dumps(trace, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{nom} · essai de {len(selection)} sur {len(pieces)} secteurs, hors bibliothèque et source Blender")


def premier_plateau():
    from ascension_blender import TourDuPremier, niveaux
    from passages_blender import Galerie, plans

    def tour(plan):
        g = TourDuPremier(plan).fabriquer()
        return g.objets, g.d

    def passage(plan):
        g = Galerie(plan)
        g.fabriquer()
        return g.objets, g.info

    return [
        ("Ascension", "niveaux", {p.id: (str(p.n), lambda p=p: tour(p)) for p in niveaux()}),
        ("Passages", "lieux", {p.nom.lower(): (p.nom, lambda p=p: passage(p)) for p in plans()}),
    ]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("sortie", type=Path)
    p.add_argument("banques", nargs="*")
    p.add_argument("--verifier", action="store_true")
    p.add_argument("--jeu", type=Path, default=ROOT / "jeu")
    args = p.parse_args(sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else None)
    if args.verifier:
        verifier(args.sortie, args.jeu)
    else:
        eprouver(args.sortie.resolve(), premier_plateau(), args.banques)
