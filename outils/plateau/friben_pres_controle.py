"""Balayer les chaussées, les petits chemins et la vue de Friben vers la parcelle."""

from argparse import ArgumentParser
from pathlib import Path
from itertools import pairwise
from math import dist
import json
import numpy as np
from surfaces import surfaces, verifier_surfaces
from degagements_quartiers import instances
from galeries_controle import Chemins
from relief_jeu import Relief
from friben_pres_plan import CENTRES, RAYONS, ARRIVEE, PORTE, SORTIE, controle_plan, detours, rues

RACINE = Path(__file__).resolve().parents[2]


def verifier(jeu, monde, carte):
    sol = Relief.depuis_disque(
        monde / "friben.bin", json.loads((monde / "friben.json").read_text(encoding="utf-8-sig"))
    )
    controle_plan(sol, json.loads(carte.read_text(encoding="utf-8-sig")))
    routes = []

    def xyz(q):
        return q[0], sol.hauteur(*q), q[1]

    pente = 0.0
    segments = 0
    for k in CENTRES:
        for i, largeur, voie in rues(sol, k):
            for j, (a, b) in enumerate(pairwise(voie)):
                nom = f"{k} voie {i}, segment {j}"
                x, y, z = xyz(a)
                u, h, v = xyz(b)
                s = abs(h - y) / dist(a, b)
                pente = max(pente, s)
                if s <= 0.2:
                    routes.append((nom, [(x, y, z), (u, h, v)], largeur, 3.21))
                else:
                    # Sur ces tronçons du disque, balayer tout le dénivelé vertical.
                    bas = min(y, h)
                    routes.append((nom, [(x, bas, z), (u, bas, v)], largeur, 3.21 + abs(h - y)))
                    segments += 1
        for i, points in enumerate(detours(k)):
            routes.append((f"{k} détour {i}", list(map(xyz, points)), 1.28, 2.44))
    axes = Chemins(routes)
    # Couloir étroit entre la terrasse du rocher et l'avant de la porte. La borne
    # de fin laisse la porte elle-même en dehors du test.
    ligne = Chemins(
        [("vue sur la masure", [(-1920.0, 58.61, 3900.0), (-1480.0, 10.4, 4230.0)], 0.21, 0.305)]
    )
    aimants = np.array(list(CENTRES.values()))
    rayons = np.array(list(RAYONS.values()))
    for t in np.linspace(0.0, 1.0, 512):
        if sol.hauteur(-1920.0 + 440.0 * t, 3900.0 + 330.0 * t) > 58.61 - 48.21 * t:
            raise ValueError(f"Relief interposé à {t:.3f}")
    # Marche dans les deux sens jusque sous l'axe du passage.
    q = tuple(x - 4.1 * r for x, r in zip(PORTE, SORTIE))
    seuil = Chemins([("retour 007", [q, PORTE, ARRIVEE], 4.4, 4.2)])

    def relire(nom, contacts, t):
        bas, haut = t[:, :, ::2].min(axis=(0, 1)), t[:, :, ::2].max(axis=(0, 1))
        k = np.linalg.norm(aimants - (bas + haut) * 0.5, axis=1).argmin()
        if np.max(((t[:, :, ::2] - aimants[k]) ** 2).sum(axis=2)) > rayons[k] ** 2:
            raise ValueError(f"{nom} déborde de la clairière {list(CENTRES)[k]}")
        axes.examiner(nom, contacts, t)
        ligne.examiner(nom, contacts, t)
        seuil.examiner(nom, contacts, t)

    fiche = json.loads((jeu / "monde/quartiers_friben.json").read_text(encoding="utf-8"))["chantiers"][
        "PresFriben"
    ]
    for cle in fiche["lots"]:
        fichier = jeu / "art/friben" / (cle + ".glb")
        verifier_surfaces(fichier)
        for nom, points, indices, _ in surfaces(fichier):
            relire(nom, nom.startswith("Appuis"), points[indices])
    for nom, c, t in instances(jeu, "friben", "PresFriben"):
        relire(nom, c, t)
    print(
        f"{len(routes)} tronçons et détours sur {sum(axes.longueurs):.2f} m · {axes.total} triangles · vue testée depuis la terrasse · pente max du disque {pente:.3%} dont {segments} tronçons au-dessus de 20 %"
    )


if __name__ == "__main__":
    cmd = ArgumentParser(description=__doc__)
    cmd.add_argument("--jeu", type=Path, default=RACINE / "jeu")
    cmd.add_argument("--monde", type=Path)
    cmd.add_argument("--carte", type=Path, default=RACINE / "docs/cartes/008-v1/donnees/traces.json")
    args = cmd.parse_args()
    verifier(args.jeu, args.monde or args.jeu / "monde", args.carte)
