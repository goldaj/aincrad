"""Contrôler le cylindre des Nacres et le glacis du nord."""

from argparse import ArgumentParser
from pathlib import Path
from itertools import pairwise
from math import dist, tau, sin, cos
import json

import numpy as np
from surfaces import surfaces, verifier_surfaces
from degagements_quartiers import instances, profil
from galeries_controle import Chemins
from relief_jeu import Relief
from tours_controle import verifier_niveaux
from nacres_plan import plans, PARVIS, CENTRE, SOL, verifier_carte

SOMMET = SOL + 100.0

RACINE = Path(__file__).resolve().parents[2]


def surface(jeu, monde, carte):
    terrain = Relief.depuis_disque(
        monde / "friben.bin", json.loads((monde / "friben.json").read_text(encoding="utf-8"))
    )
    voie = verifier_carte(carte)
    if terrain.plan["voies"][3][-1] != list(CENTRE):
        raise ValueError("Aplomb du pont nord")
    lignes = [
        (3, [(0.0, SOL, -4055.0), (0.0, SOL, -4140.0)], voie["largeur"], 3.236),
        (
            "Anneau",
            [(60.0 * sin(i * tau / 112), SOL, CENTRE[1] + 60.0 * cos(i * tau / 112)) for i in range(113)],
            3.371,
            2.911,
        ),
    ]
    for s in (-1, 1):
        lignes.append((f"Conque{s}", [(x * s, SOL, CENTRE[1]) for x in (60.0, 76.0)], 3.174, 2.734))
    mesure = Chemins(lignes)
    doc = json.loads((jeu / "monde/quartiers_friben.json").read_text(encoding="utf-8"))
    fiche = doc["chantiers"]["TourFriben"]
    portees = []
    for cle in fiche["lots"]:
        fichier = jeu / f"art/friben/{cle}.glb"
        verifier_surfaces(fichier)
        for objet, pts, indices, _ in surfaces(fichier):
            mesure.examiner(objet, objet.startswith("Appuis"), pts[indices])
            if cle == "nord_cylindre":
                portees.append((objet, pts[indices], objet.startswith("Appuis")))
    for objet, appui, tri in instances(jeu, "friben", "TourFriben"):
        mesure.examiner(objet, appui, tri)
        if np.linalg.norm(tri[:, :, ::2] - CENTRE, axis=2).max() > 85.001:
            raise ValueError(f"{objet} sort de la réserve")
        if objet.startswith(("Ailette", "Pavois", "Baie", "Blason")):
            portees.append((objet, tri, appui))
    appuis = []
    borne = 0.0
    for nom, t, contact in portees:
        r = np.linalg.norm(t[:, :, ::2] - CENTRE, axis=2).max()
        borne = max(borne, r)
        if r > 52.001 or t[:, :, 1].max() > SOMMET + 0.002:
            raise ValueError(f"{nom} déborde · R{r:.3f} Y{t[:, :, 1].max():.3f}")
        if contact:
            appuis.append(t)
    h = profil(np.concatenate(appuis), [CENTRE], -999.0, SOMMET + 1.0)[0]
    if abs(h - SOMMET) > 0.002 or abs(borne - 52.0) > 0.002:
        raise ValueError("Dimensions finales du cylindre")
    # Les reliefs en dévers sont évalués séparément des ouvrages.
    n = 0
    maximum = 0.0
    for nom, ligne, largeur, _ in lignes:
        for a, b in pairwise(ligne):
            longueur = dist(a[::2], b[::2])
            dx, dz = (b[0] - a[0]) / longueur, (b[2] - a[2]) / longueur
            for d in (-largeur * 0.442, 0.0, largeur * 0.442):
                precedent = None
                count = max(1, round(longueur / 0.56))
                for i in range(count + 1):
                    s = longueur * i / count
                    x, z = a[0] + s * dx - d * dz, a[2] + s * dz + d * dx
                    hauteur = terrain.hauteur(round(x, 8), round(z, 8))
                    if dist(CENTRE, (x, z)) < 82.0 and abs(hauteur - SOL) > 0.03:
                        raise ValueError(f"Seuil du fût · Y {hauteur}")
                    if precedent is not None:
                        pente = abs(hauteur - precedent) * count / longueur
                        maximum = max(maximum, pente)
                        if pente > 0.55:
                            raise ValueError(f"Ressaut {nom} près de {(x, z)} · pente {pente}")
                    precedent = hauteur
                    n += 1
    print(
        f"Fût R{borne:.3f} m · sommet {h:.3f} m · {len(lignes)} voies sur {sum(mesure.longueurs):.2f} m · "
        f"{n} points de terrain, pente max {maximum:.3f}, {mesure.total} triangles"
    )


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--jeu", type=Path, default=RACINE / "jeu")
    p.add_argument("--monde", type=Path)
    p.add_argument("--carte", type=Path, default=RACINE / "docs/cartes/008-v1")
    p.add_argument("--parvis", type=int, default=PARVIS)
    p.add_argument("--surface", action="store_true", help="Limiter l'essai aux abords")
    args = p.parse_args()
    surface(args.jeu, args.monde or args.jeu / "monde", args.carte)
    if not args.surface:
        total, saut = verifier_niveaux(args.jeu, "nacres", plans(args.carte, args.parvis))
        print(f"20 niveaux, {total} appuis, surélévation locale {saut:.5f} m")
