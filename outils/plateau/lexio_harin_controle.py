"""Contrôler sur les GLB posés les voies 12 à 15, les détours et les quatre atterrissages."""

from argparse import ArgumentParser
from pathlib import Path
import json

import numpy as np

from degagements_quartiers import instances
from galeries_controle import Chemins
from surfaces import surfaces, verifier_surfaces
from lexio_harin_plan import axes, detours, escaliers
from relief_jeu import Relief


def verifier(jeu, monde):
    sol = Relief.depuis_disque(
        monde / "lexio.bin", json.loads((monde / "lexio.json").read_text(encoding="utf-8"))
    )
    plans = axes(sol)
    lignes = []
    for n, axe in plans.items():
        lignes.append((n, axe.points, 2.54, 2.8))
        for nom, _, _, bout in escaliers(n, axe):
            lignes.append((f"{n}_{nom}", bout.points, 1.33, 2.6))
            for d in (-0.624, 0.0, 0.624):
                x, y, z = bout.rive(bout.fin, d)
                if abs(y - sol.hauteur(x, z)) > 0.05:
                    raise ValueError(f"{n} saut au retour de l'eau")
        for nom, _, _, bout, _ in detours(n, axe):
            lignes.append((f"{n}_{nom}", bout.points, 1.79, 2.6))
    mesure = Chemins(lignes)
    doc = json.loads((jeu / "monde/quartiers_lexio.json").read_text(encoding="utf-8"))
    fiche = doc["chantiers"]["HarinLexio"]
    for cle in fiche["lots"]:
        fichier = jeu / f"art/lexio/{cle}.glb"
        verifier_surfaces(fichier)
        for objet, pts, indices, _ in surfaces(fichier):
            mesure.examiner(objet, objet.startswith("Appuis"), pts[indices])
    for objet, appui, tri in instances(jeu, "lexio", "HarinLexio"):
        mesure.examiner(objet, appui, tri)
    mesure.sondes(0.31)
    # Les appuis seuls supportent tous les cheminements. Le terrain ne doit pas les percer.
    for index, f in sol.plan["secteurs"].items():
        j, i = divmod(int(index), sol.cote)
        debut = (np.array([i, j]) - sol.cote * 0.5) * sol.pas
        m = (mesure.max[:, ::2] >= debut).all(axis=1) & (mesure.min[:, ::2] <= debut + sol.pas).all(axis=1)
        if not np.any(m):
            continue
        triangles = set(t for faces in sol.secteur(int(index)).values() for t in faces)
        if triangles:
            mesure.examiner(f"relief {index}", False, np.array(list(triangles)))
    for n, ligne in plans.items():
        for d in (-1.24, 0.0, 1.24):
            x, y, z = ligne.rive(ligne.fin, d)
            ecart = y - sol.hauteur(x, z)
            if abs(ecart) > 0.082:
                raise ValueError(f"{n} saut de {ecart:.3f} m en rive")
    print(f"{len(lignes)} trajets, {mesure.total} triangles avec relief, 4 rives raccordées")


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--jeu", type=Path, default=Path(__file__).resolve().parents[2] / "jeu")
    p.add_argument("--monde", type=Path)
    a = p.parse_args()
    verifier(a.jeu, a.monde or a.jeu / "monde")
