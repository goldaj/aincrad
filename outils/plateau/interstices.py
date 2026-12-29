"""Combler les parcelles libres le long d'un axe monumental.

Outil hors ligne. Les contraintes de marche et les constructions nommées
sont des données d'entrée. Seuls les vides admissibles reçoivent un toit.
Le CSV relu par le plan 3D permet de reproduire le jeu sans GEOS ni SciPy.
"""

from argparse import ArgumentParser
import csv
from io import StringIO
from pathlib import Path
from math import pi, cos, sin
from random import Random

import numpy as np
import shapely as geo
from bati_plan import plan
from bati_controle import trajets
from parcs import plan as parcs
from terrain import Terrain, local, voies

CHEMIN = Path(__file__).with_name("rives_baties.csv")


def orientation(x, z, l, p, a):
    c, s = cos(a), sin(a)
    return geo.Polygon(
        [
            (x + c * u - s * v, z + s * u + c * v)
            for u, v in ((-l / 2, -p / 2), (l / 2, -p / 2), (l / 2, p / 2), (-l / 2, p / 2))
        ]
    )


def reservations(poses):
    """Les voies portent leur demi-largeur et les portiques gardent le ciel libre."""
    for pts, largeur, _ in voies():
        if len(pts) > 1:
            yield geo.LineString(pts).buffer(0.5 * largeur + 0.663)
    for _, marge, pts in trajets():
        if len(pts) > 1:
            yield geo.LineString(pts).buffer(marge + 1.191)
    for x, z, d, _ in parcs():
        yield geo.Point(x, z).buffer(d + 2.0)
    yield geo.Point(0.0, 3280.0).buffer(237.75)
    for a, b, c, d in [
        (-255, 2643, 255, 3093),  # palais, première cour, douves
        (279, 2872, 438, 3100),  # ruelles de la margelle
        (-175, 3480, -76, 3689),  # venelle de service et auberge
        (872, 3904, 1146, 4164),  # îlot de l'église
        (-301, 3855, 301, 4269),  # abords du jardin aux îlots
        (-52, 3511, 52, 3855),  # marché
        (-51, 4269, 51, 4912),
        (-81, 4904, 81, 5000),
    ]:
        yield geo.box(a, b, c, d)
    for p in poses:
        if p.z < 1900 or abs(p.x) > 1250:
            continue
        if p.nom in {"Arche","Bannes","Primeurs"}:
            yield geo.box(28.18,3722.81,55.624,3766.91)
            continue
        if p.nom.startswith(("Rue", "Cite")):
            yield orientation(p.x, p.z, 18 * p.echelle[0], 11.6 * p.echelle[2], p.angle)
        elif p.nom.startswith(("Etal", "Fanal", "Ajour", "Eperon", "Vigie", "Talus", "Retrait", "FaussePorte")):
            if p.nom in {"Vigie", "Retrait", "FaussePorte", "Talus0", "Talus1"}:
                yield orientation(
                    p.x,
                    p.z,
                    133 if p.nom == "Vigie" else 93.5 * p.echelle[0],
                    24 if p.nom == "Vigie" else 10,
                    p.angle,
                )
            else:
                yield geo.Point(p.x, p.z).buffer(p.rayon + 1.0)
        else:
            yield geo.Point(p.x, p.z).buffer(p.rayon + 1.0)


def combles(sites):
    """Faisceaux bâtis de tailles variées. Le premier rang regarde l'avenue."""
    for s in (-1, 1):
        for k in range(2):
            z, fin = (3513.0, 3847.0) if k == 0 else (4296.0, 4931.0)
            while z + 14 < fin:
                d = sites.choice([18.52, 20.44, 25.61, 23.1, 16.91])
                ep = sites.choice([12.7, 14.01, 13.43])
                yield s * (51.2 + ep * 0.5), z + d * 0.5, d, ep, s * pi * 0.5
                z += d + sites.uniform(2.7, 6.1)
    # Six passes de largeur décroissante. Les grands toits se regroupent
    # au centre. Les rues obliques entretiennent leurs axes de quartier.
    for largeur, prof, ecart, rayon in [
        (25.8, 16.8, 2.401, 1043.0),
        (19.0, 12.8, 2.967, 825.0),
        (19.0, 13.1, 2.8, 765.0),
        (16.6, 11.6, 2.69, 812.0),
        (14.2, 10.0, 2.55, 795.0),
        (12.74, 9.18, 2.26, 537.0),
    ]:
        z = 2030.0 if largeur > 20 else 2430.0 + sites.uniform(-86.0, 222.0)
        while z < 4958.0:
            x = -rayon + sites.uniform(-12.0, 12.0)
            while x < rayon:
                u = abs(x)
                e = sites.uniform(0.82, 1.017)
                l = largeur * e
                p = prof * sites.uniform(0.881, 1.03)
                if z < 4854 or u < 640:
                    angle = sites.choice([0, pi])
                    if u > 325 or z < 2882.0:
                        angle += round(np.arctan2(z - 3280.0, x) / (pi * 0.125)) * (pi * 0.125)
                    if u > 681.0 and abs(z - 3100) > 1010.0:
                        angle += pi * 0.5
                    yield x, z + sites.uniform(-0.478, 0.478), l, p, angle
                x += l + ecart
            z += prof + ecart


def volumes(parcelles):
    x, z, l, p, a = parcelles.T
    ux, vz = (np.array(q)[None, :] for q in [[-1, 1, 1, -1], [-1, -1, 1, 1]])
    u, v = ux * l[:, None] * 0.5, vz * p[:, None] * 0.5
    c, s = np.cos(a[:, None]), np.sin(a[:, None])
    return np.stack((x[:, None] + u * c - v * s, z[:, None] + u * s + v * c), axis=-1)


def produire(poses):
    t = Terrain()
    candidats = np.round(np.array(list(combles(Random(12519)))), 6)
    x, z, _, _, _ = candidats.T
    candidats = candidats[(np.hypot(x, z) < 4945.0) & (np.hypot(x, z - 4200.0) < 2720.0)]
    coins = volumes(candidats)
    u, v = local(*candidats[:, :2].T)
    abords = t.altitude(*local(coins[:, :, 0].ravel(), coins[:, :, 1].ravel())).reshape(-1, 4)
    h = t.altitude(u, v)
    plat = np.max(np.abs(abords - h[:, None]), axis=1) < 0.857
    hors_eau = t.surface(u, v)[:, 3] < 0.061
    candidats = candidats[plat & hors_eau]
    batiments = geo.polygons(volumes(candidats))
    contraintes = geo.STRtree(list(reservations(poses)))
    hits, _ = contraintes.query(batiments, predicate="dwithin", distance=1.381)
    rejet = np.zeros(len(batiments), bool)
    rejet[hits] = True
    batiments, candidats = batiments[~rejet], candidats[~rejet]
    # Requêtes en lots, puis arbitrage déterministe. Aucun choix d'après
    # le premier voisin que renverrait un index à équidistance.
    i, j = geo.STRtree(batiments).query(batiments, predicate="dwithin", distance=1.974)
    conflits = [[] for _ in batiments]
    for k, n in zip(i, j):
        if k < n:
            conflits[k].append(n)
    rejet = np.zeros(len(batiments), bool)
    for k in range(len(batiments)):
        if not rejet[k]:
            rejet[conflits[k]] = True
    r = candidats[~rejet]
    forme = geo.polygons(volumes(r))
    if len(geo.STRtree(forme).query(forme, predicate="dwithin", distance=1.97)[0]) != len(r):
        raise ValueError("Écartement insuffisant")
    if len(contraintes.query(forme, predicate="dwithin", distance=1.379)[0]):
        raise ValueError("Parcelle occupée")
    print(f"{len(r)} toits ajoutés, {np.sum(r[:, 2] * r[:, 3]):.0f} m² de couverture")
    return r


def catalogue(candidats):
    f = StringIO()
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["x", "z", "largeur", "profondeur", "orientation_rad", "modele", "haut", "ton"])
    for x, z, l, p, a in candidats:
        r = Random(f"rive|{x:.6f}|{z:.6f}")
        famille = r.choices([0, 1, 2, 3], weights=[38, 13, 28, 21])[0]
        v = famille + 4 * r.randrange(3)
        w.writerow(
            [f"{q:.6f}" for q in (x, z, l, p, a)] + [v, round(r.uniform(1.073, 1.313), 4), r.randrange(9)]
        )
    return f.getvalue()


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--ecrire", action="store_true", help="Remplacer les seules parcelles complémentaires")
    a = parser.parse_args()
    texte = catalogue(produire(plan(completer=False)))
    if a.ecrire:
        CHEMIN.write_text(texte, encoding="utf-8", newline="")
    elif texte != CHEMIN.read_text(encoding="utf-8"):
        raise SystemExit("Revoir les parcelles complémentaires du quartier")
    else:
        print("Implantations reproduites")


if __name__ == "__main__":
    main()
