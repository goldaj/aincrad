"""Contrôler la tour de l'ouest, le fût en surface, la gorge et les côtes de la plaine."""

from argparse import ArgumentParser
from pathlib import Path
from itertools import pairwise
from math import dist
import json

import numpy as np
from surfaces import surfaces, verifier_surfaces
from degagements_quartiers import instances, profil
from galeries_controle import Chemins
from relief_jeu import Relief
from tours_controle import verifier_niveaux
from aiguilles_plan import plans, PARVIS, CENTRE
from lexio_tour_plan import routes, traverses, SOL, SOMMET

RACINE = Path(__file__).resolve().parents[2]


def surface(jeu, monde):
    terrain = Relief.depuis_disque(
        monde / "lexio.bin", json.loads((monde / "lexio.json").read_text(encoding="utf-8"))
    )
    axes = routes(terrain)
    lignes = []
    for i, axe in axes.items():
        debut, fin = (0.0, axe.fin) if i == 3 else (182.0, 1082.0)
        points = [axe.position(s) for s in axe.decoupe(debut, fin, 5.0)]
        lignes.append((i, points, terrain.plan["largeurs"][i], 3.16))
    for k, tr in enumerate(traverses(terrain, axes[3])):
        lignes.append((f"passage{k}", tr.points, 2.1, 2.55))
    mesure = Chemins(lignes)
    doc = json.loads((jeu / "monde/quartiers_lexio.json").read_text(encoding="utf-8"))
    fiche = doc["chantiers"]["TourLexio"]
    portees = []
    for cle in fiche["lots"]:
        fichier = jeu / f"art/lexio/{cle}.glb"
        verifier_surfaces(fichier)
        for objet, pts, indices, _ in surfaces(fichier):
            mesure.examiner(objet, objet.startswith("Appuis"), pts[indices])
            if cle == "lexio_ouest":
                portees.append((objet, pts[indices], objet.startswith("Appuis")))
    for objet, appui, tri in instances(jeu, "lexio", "TourLexio"):
        mesure.examiner(objet, appui, tri)
        if objet.startswith(("Ogive", "Eperon")):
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
                    hauteur = terrain.hauteur(x, z)
                    if dist(CENTRE, (x, z)) < 62.0 and abs(hauteur - SOL) > 0.003:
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
    p.add_argument("--carte", type=Path, default=RACINE / "docs/cartes/007-v1")
    p.add_argument("--parvis", type=int, default=PARVIS)
    p.add_argument("--surface", action="store_true", help="Limiter l'essai aux abords")
    args = p.parse_args()
    surface(args.jeu, args.monde or args.jeu / "monde")
    if not args.surface:
        total, saut = verifier_niveaux(args.jeu, "aiguilles", plans(args.carte, args.parvis))
        print(f"20 niveaux, {total} appuis, surélévation locale {saut:.5f} m")
