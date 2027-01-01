"""Balayer les entrées, la salle et le bassin à partir des GLB exportés."""

from argparse import ArgumentParser
from pathlib import Path
from itertools import pairwise
from math import ceil, dist, hypot
import json
from surfaces import surfaces, verifier_surfaces
from degagements_quartiers import instances
from galeries_controle import Chemins
from relief_jeu import Relief
from friben_chateau_plan import (
    TOUR_DE_COUR,
    controle_plan,
    couronne,
    pont,
    volee,
    hauteur,
    BALCON,
    AILE,
    CENTRE,
)

RACINE = Path(__file__).resolve().parents[2]


def verifier(jeu, monde, carte):
    sol = Relief.depuis_disque(
        monde / "friben.bin", json.loads((monde / "friben.json").read_text(encoding="utf-8-sig"))
    )
    controle_plan(sol, json.loads(carte.read_text(encoding="utf-8-sig")))
    routes = []
    for i in (1, 2, 4):
        voie = [
            (x, hauteur(sol, x, z), z) for x, z in sol.plan["voies"][i] if hypot(x, z - CENTRE[1]) < 530.0
        ]
        routes.append((f"voie{i}", voie, sol.plan["largeurs"][i], 3.37))

    def traverser(nom, pts, width=3.12):
        routes.append((nom, [(x, hauteur(sol, x, z), z) for x, z in pts], width, 2.77))

    traverser("transept", [(-181.0, -310.0), (142.0, -310.0)], 4.0)
    traverser("nef", [(0.0, -221.0), (0.0, -365.0)], 5.0)
    poses = [("bassin", pont(sol), 3.369, 2.674), ("chemin de ronde du bassin", couronne(), 2.631, 2.478)]
    for s in (-1, 1):
        poses.append((f"Volée{s}", volee(s) + [(s * AILE, BALCON, -366.547)], 2.424, 2.52))
        traverser(f"Approche{s}", [(s * AILE, -310.0), (s * AILE, -318.0)], 2.366)
    poses.append(("Tribune", [(-20.0, BALCON, -366.547), (20.0, BALCON, -366.547)], 2.642, 2.641))
    poses.append(("Trône", [(0.0, BALCON, -366.547), (0.0, BALCON, -373.52)], 2.864, 2.694))
    contour = []
    for a, b in pairwise(TOUR_DE_COUR):
        n = ceil(dist(a, b) / 7.6)
        contour.extend([(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n)])
    traverser("Pourtour du palais", contour + [contour[0]], 3.62)
    for s in (-1, 1):
        for z in (-232.0, -385.0):
            traverser(f"Portique {s} {z}", [(55.0 * s, z), (103.0 * s, z)], 3.417)
        traverser(f"Roseraie {s}", [(77.0 * s, -158.0), (77.0 * s, -243.0)], 2.362)
    traverser("Carte", [(-65.0, -310.0), (-65.0, -306.56)], 1.989)
    traverser("Table", [(-58.0, -310.0), (-58.0, -313.0)], 2.031)
    traverser("Orgue", [(74.0, -310.0), (74.0, -315.0)], 2.037)
    traverser("Globe", [(76.0, -310.0), (76.0, -306.32)], 2.018)
    axes = Chemins(routes)
    passer = Chemins(poses)
    maxi = -1000.0
    alignement = 0.0
    total = 0
    for nom, voie, largeur, _ in routes + poses:
        for a, b in pairwise(voie):
            longueur = dist(a[::2], b[::2])
            dx = (b[0] - a[0]) / longueur
            dz = (b[2] - a[2]) / longueur
            pas = ceil(longueur / 0.484)
            for s in (-0.43, 0.0, 0.43):
                for i in range(pas + 1):
                    x = a[0] + (b[0] - a[0]) * i / pas - dz * largeur * s
                    z = a[2] + (b[2] - a[2]) * i / pas + dx * largeur * s
                    h = hauteur(sol, x, z)
                    attendu = a[1] + (b[1] - a[1]) * i / pas
                    if nom in ("bassin", "chemin de ronde du bassin") and h > attendu + 0.079:
                        raise ValueError(f"{nom} sur le terrain en {(x, z, h, attendu)}")
                    if nom == "bassin" and (abs(x + 420.0) < 0.08 or abs(x + 181.0) < 0.08):
                        alignement = max(alignement, abs(h - attendu))
                    total += 1
    if alignement > 0.081:
        raise ValueError(f"Seuil du pont {alignement:.3f}")

    def relire(nom, contacts, t):
        nonlocal maxi
        maxi = max(maxi, float(t[:, :, 1].max()))
        axes.examiner(nom, contacts, t)
        passer.examiner(nom, contacts, t)

    fiche = json.loads((jeu / "monde/quartiers_friben.json").read_text(encoding="utf-8"))["chantiers"][
        "ChateauFriben"
    ]
    for cle in fiche["lots"]:
        fichier = jeu / "art/friben" / (cle + ".glb")
        verifier_surfaces(fichier)
        for nom, points, indices, _ in surfaces(fichier):
            relire(nom, nom.startswith("Appuis"), points[indices])
    for nom, c, t in instances(jeu, "friben", "ChateauFriben"):
        relire(nom, c, t)
    passer.sondes(0.21)
    print(
        f"{len(routes)} trajets au sol sur {sum(axes.longueurs):.2f} m · {total} relevés · {axes.total} triangles · pointe {maxi:.3f} m · raccord du pont {alignement:.3f} m"
    )


if __name__ == "__main__":
    cmd = ArgumentParser(description=__doc__)
    cmd.add_argument("--jeu", type=Path, default=RACINE / "jeu")
    cmd.add_argument("--monde", type=Path)
    cmd.add_argument("--carte", type=Path, default=RACINE / "docs/cartes/008-v1/donnees/traces.json")
    args = cmd.parse_args()
    verifier(args.jeu, args.monde or args.jeu / "monde", args.carte)
