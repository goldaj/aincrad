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
from bati_plan import plan, rives_baties, logettes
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


def reservations(poses, ateliers=False, abords=False):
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
        (-224, 2643, 224, 3093) if abords else (-255, 2643, 255, 3093),  # palais, première cour, douves
        (279, 2872, 438, 3100),  # ruelles de la margelle
        (-143, 3528, -91, 3596) if ateliers else (-175, 3480, -76, 3689),  # venelle de service et auberge
        (872, 3904, 1146, 4164),  # îlot de l'église
        (-249, 3921, 249, 4199) if abords else (-301, 3855, 301, 4269),  # jardin et ses lisières
        (-52, 3511, 52, 3855),  # marché
        (-51, 4269, 51, 4912),
        (-81, 4904, 81, 5000),
    ]:
        yield geo.box(a, b, c, d)
    for p in poses:
        if p.z < 1900 or abs(p.x) > 1250:
            continue
        if p.nom in {"Arche", "Bannes", "Primeurs"}:
            yield geo.box(28.18, 3722.81, 55.624, 3766.91)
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


def catalogue(candidats, atelier=False):
    f = StringIO()
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["x", "z", "largeur", "profondeur", "orientation_rad", "modele", "haut", "ton"])
    for x, z, l, p, a in candidats:
        r = Random(f"rive|{x:.6f}|{z:.6f}")
        if atelier:
            w.writerow(
                [f"{q:.6f}" for q in (x, z, l, p, a)]
                + [r.randrange(6), round(r.uniform(0.936, 1.112), 4), r.randrange(9)]
            )
            continue
        famille = r.choices([0, 1, 2, 3], weights=[38, 13, 28, 21])[0]
        v = famille + 4 * r.randrange(3)
        w.writerow(
            [f"{q:.6f}" for q in (x, z, l, p, a)] + [v, round(r.uniform(1.073, 1.313), 4), r.randrange(9)]
        )
    return f.getvalue()


def voisins(poses):
    """La cour suit les murs mitoyens, avec du jour entre les rives."""
    # Les deux façades de la venelle et leur ciel restent libres. Occuper
    # la parcelle au sud et les fonds des alignements qui bordent le jardin.
    for ligne, (z, a, b) in enumerate(
        [
            (3526, -179, -70),
            (3551, -176, -73),
            (3576, -176, -73),
            (3601, -179, -73),
            (3626, -176, -73),
            (3651, -176, -73),
            (3676, -176, -73),
            (3696, -176, -73),
        ]
    ):
        for x in range(a, b, 13):
            for k in range(3):
                for i in range(3):
                    yield x + i * 2.7, z + k * 7.7, 10.43, 7.23, pi * (ligne % 2)
    for numero, p in enumerate(poses):
        if not (p.nom.startswith("Cite") and abs(p.x) < 704 and 2667 < p.z < 4883):
            continue
        sx, _, sz = p.echelle
        a, b = 9.0 * sx, 5.8 * sz
        # Les parcelles R suivaient 17 261 poses lors du relevé initial.
        # Leur identité ne dépend pas du nombre de gradins ou de réverbères
        # ajoutés depuis dans un autre quartier du plateau.
        if p.origine.startswith("R"):
            numero = 17_261 + int(p.origine[1:])
        for instant, (l, d) in enumerate(((13.34, 8.82), (11.182, 7.961), (9.013, 6.78), (7.851, 5.96))):
            gen = Random(f"cour/{numero}/{instant}")
            espacement = gen.uniform(1.626, 2.532)
            l *= gen.uniform(0.913, 1.052)
            d *= gen.uniform(0.97, 1.057)
            # Une seconde façade tournée sur le passage qui reste libre.
            for s in (-1, 1):
                for i in range(2):
                    q = gen.uniform(-0.272, 0.272)
                    u, v = (
                        (q * a, s * (b + espacement + d * 0.5))
                        if i == 0
                        else (s * (a + espacement + d * 0.5), q * b)
                    )
                    angle = p.angle + ((pi if s < 0 else 0) if not i else -s * pi / 2)
                    x, z = p.local(u, v)
                    yield x, z, l, d, angle
                    u, v = (
                        (q * a, s * (b + espacement + l * 0.5))
                        if i == 0
                        else (s * (a + espacement + l * 0.5), q * b)
                    )
                    x, z = p.local(u, v)
                    yield x, z, l, d, angle + 0.5 * pi


def cours(poses):
    t = Terrain()
    candidats = np.round(np.array(list(voisins(poses))), 6)
    x, z, l, p, _ = candidats.T
    choisis = (np.hypot(x, z) < 4944.0) & (np.abs(x) < 696.0)
    candidats = candidats[choisis]
    # Les grandes unités passent d'abord. La superficie départage les
    # implantations, et l'ordre du tirage les éventuelles égalités.
    candidats = candidats[np.argsort(-candidats[:, 2] * candidats[:, 3], kind="stable")]
    parcelles = volumes(candidats)
    u, v = local(*candidats[:, :2].T)
    h = t.altitude(u, v)
    coin = t.altitude(*local(parcelles[:, :, 0].ravel(), parcelles[:, :, 1].ravel())).reshape(-1, 4)
    sec = t.surface(u, v)[:, 3] < 0.011
    ok = (np.max(np.abs(coin - h[:, None]), axis=1) < 0.472) & sec
    candidats = candidats[ok]
    formes = geo.polygons(parcelles[ok])
    contraintes = geo.STRtree(list(reservations(poses, ateliers=True)))
    hits, _ = contraintes.query(formes, predicate="dwithin", distance=1.557)
    rejet = np.zeros(len(formes), bool)
    rejet[hits] = True
    formes, candidats = formes[~rejet], candidats[~rejet]
    r, s = geo.STRtree(formes).query(formes, predicate="dwithin", distance=2.061)
    conflits = [[] for _ in formes]
    for i, j in zip(r, s):
        if i < j:
            conflits[i].append(j)
    rejet = np.zeros(len(formes), bool)
    for i in range(len(formes)):
        if not rejet[i]:
            rejet[conflits[i]] = True
    final = candidats[~rejet]
    retenues = formes[~rejet]
    r, s = geo.STRtree(retenues).query(retenues, predicate="dwithin", distance=2.06)
    if np.any(r != s) or contraintes.query(retenues, predicate="dwithin", distance=1.556)[0].size:
        raise ValueError("Cour occupée ou passage resserré")
    print(f"{len(final)} ateliers, {(final[:, 2] * final[:, 3]).sum():.0f} m² d'emprise")
    return final


def retours(poses, ateliers):
    """Les façades aux abords de l'axe du lac. Laisser les premiers numéros intacts."""
    contraintes = list(reservations(poses, ateliers=True, abords=True))
    contraintes.extend(geo.polygons(volumes(ateliers)))
    index = geo.STRtree(contraintes)
    t = Terrain()

    # Contour des douves, marges du parc, dévers des rues transverses.
    # Les candidats viennent par rangs, en gardant un jour différent d'une
    # rangée à la suivante. Tourner une aile pour rompre les longs alignements.
    def rangs():
        for numero, (x0, x1, z0, z1) in enumerate(
            (
                (-351, 351, 2788, 3122),
                (-443, 443, 3122, 3824),
                (-457, 457, 3824, 4313),
                (-376, 376, 4313, 4483),
                (-281, 281, 4483, 4813),
            )
        ):
            g = Random(f"retoit/{numero}")
            for j, (longueur, largeur, pas) in enumerate(
                ((15.51, 10.385, 7.61), (12.07, 8.44, 5.79), (8.64, 6.117, 4.971))
            ):
                for i, z in enumerate(np.arange(z0, z1, pas)):
                    for x in np.arange(x0 + (i % 3) * pas * 0.283, x1, pas):
                        if (abs(x) < 225 and z < 3431) or (abs(x) < 246 and 3902 < z < 4218):
                            continue
                        q = g.randrange(4)
                        angle = q * pi / 2
                        if abs(x) > 308 and (j == 0 or i % 3 == 2):
                            angle += 0.157 if x > 0 else -0.132
                        yield (
                            x,
                            z,
                            longueur * g.uniform(0.936, 1.034),
                            largeur * g.uniform(0.971, 1.041),
                            angle,
                        )

    # Travailler par groupes pour limiter la mémoire des requêtes spatiales.
    valides = []
    candidats = np.round(np.array(list(rangs())), 6)
    for debut in range(0, len(candidats), 4096):
        lot = candidats[debut : debut + 4096]
        formes = geo.polygons(volumes(lot))
        blocages, _ = index.query(formes, predicate="dwithin", distance=1.844)
        libre = np.ones(len(formes), bool)
        libre[blocages] = False
        valides.append(lot[libre])
    libres = np.concatenate(valides)
    libres = libres[np.argsort(-libres[:, 2] * libres[:, 3], kind="stable")]
    coins = volumes(libres)
    u, v = local(*libres[:, :2].T)
    h = t.altitude(u, v)
    v0, v1 = local(coins[:, :, 0].ravel(), coins[:, :, 1].ravel())
    niveau = t.altitude(v0, v1).reshape(-1, 4)
    dalles = np.max(abs(niveau - h[:, None]), axis=1) < 0.418
    sec = (t.surface(u, v)[:, 3] < 0.01) & (t.surface(v0, v1)[:, 3].reshape(-1, 4).max(axis=1) < 0.023)
    eligibles = libres[sec & dalles]
    empreintes = geo.polygons(volumes(eligibles))
    arbre = geo.STRtree(empreintes)
    pris = np.zeros(len(eligibles), bool)
    gardes = []
    for i, forme in enumerate(empreintes):
        if not pris[i]:
            gardes.append(i)
            pris[arbre.query(forme, predicate="dwithin", distance=2.28)] = True
    ilots = empreintes[gardes]
    r, s = geo.STRtree(ilots).query(ilots, predicate="dwithin", distance=2.278)
    if np.any(r != s) or index.query(ilots, predicate="dwithin", distance=1.841)[0].size:
        raise ValueError("Percée ou réserve obstruée")
    final = eligibles[gardes]
    print(f"{len(final)} retours sur cour, {(final[:, 2] * final[:, 3]).sum():.0f} m² d'emprise")
    return final


def saillies(poses):
    # Mesurer le débord en plan, sans étendre les appuis au sol.
    # Les branches passent avant les consoles. Les saillies ne créent
    # aucun obstacle et n'interviennent donc pas dans le calcul des semis.
    from terrain import HORUNKA, MONDE
    from flore import SOL0
    from flore_controle import ouvrir

    semis, genres = ouvrir(MONDE.parent)
    xs, zs = semis[:, 3] + HORUNKA[0], semis[:, 11] + HORUNKA[1]
    sel = (genres < SOL0) & (np.abs(xs) < 753) & (zs > 2723) & (zs < 4959)
    arbres = geo.buffer(geo.points(xs[sel], zs[sel]), np.maximum(1.7, semis[sel, 15] * 0.316), quad_segs=5)
    obstacles = list(reservations(poses, ateliers=True))
    contraintes = geo.STRtree(obstacles + list(arbres))
    prop, planche, proprio = [], [], []
    for i, p in enumerate(poses):
        if not (p.nom.startswith("Cite") and abs(p.x) < 708 and 2800 < p.z < 4917):
            continue
        sx, sy, sz = p.echelle
        for j in range(4):
            lat = j % 2
            a = p.angle - j * pi / 2
            u, v = (sz, sx) if lat else (sx, sz)
            w = (10.61 if lat else 16.97) * u
            z = (8.32 if lat else 5.12) * v
            for k, brassee in enumerate((5.14, 3.19, 1.97)):
                d = brassee * v
                if d > 6.85:
                    continue
                x, q = p.x - (z + d * 0.5) * sin(a), p.z + (z + d * 0.5) * cos(a)
                prop.append((x, q, w, d, a))
                planche.append((i, j, k, w * d))
                proprio.append((p.x, p.z))
    candidats = np.array(prop, dtype=float)
    a = np.argsort(-np.array(planche)[:, 3], kind="stable")
    formes = geo.polygons(volumes(candidats[a]))
    centre = np.array(proprio)[a]
    r, s = contraintes.query(formes, predicate="dwithin", distance=0.472)
    lieux = geo.get_coordinates(geo.centroid(contraintes.geometries))
    autre = (s >= len(obstacles)) | (np.linalg.norm(centre[r] - lieux[s], axis=1) > 0.0001)
    rejet = np.zeros(len(a), bool)
    rejet[r[autre]] = True
    a, formes = a[~rejet], formes[~rejet]
    r, s = geo.STRtree(formes).query(formes, predicate="dwithin", distance=0.281)
    conflits = [[] for _ in formes]
    for i, j in zip(r, s):
        if i < j:
            conflits[i].append(j)
    rejet = np.zeros(len(formes), bool)
    for i in range(len(formes)):
        if not rejet[i]:
            rejet[conflits[i]] = True
    q = a[~rejet]
    print(f"{len(q)} auvents, {np.array(planche)[q, 3].sum():.0f} m² d'ombre")
    # Même emprise pour les trois distances de rendu. Tous les couples
    # de voisins, y compris les deux ailes d'angle, sont vérifiés après tri.
    gardes = formes[~rejet]
    r, s = geo.STRtree(gardes).query(gardes, predicate="dwithin", distance=0.28)
    if np.any(r != s):
        raise ValueError("Deux avant-toits se recoupent")
    f = StringIO()
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["maison", "face", "portee"])
    for choix in q:
        i, j, k, _ = planche[choix]
        w.writerow([poses[i].origine, j, k])
    return f.getvalue()


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--ecrire", action="store_true", help="Remplacer les seules parcelles complémentaires")
    a = parser.parse_args()
    initial = plan(completer=False)
    texte = catalogue(produire(initial))
    if a.ecrire:
        CHEMIN.write_text(texte, encoding="utf-8", newline="")
    elif texte != CHEMIN.read_text(encoding="utf-8"):
        raise SystemExit("Revoir les parcelles complémentaires du quartier")
    else:
        print("Implantations reproduites")
    chemin = CHEMIN.with_name("logettes.csv")
    quartiers = initial + list(rives_baties())
    premiers = cours(quartiers)
    ateliers = catalogue(np.vstack((premiers, retours(quartiers, premiers))), atelier=True)
    if a.ecrire:
        chemin.write_text(ateliers, encoding="utf-8", newline="")
    elif ateliers != chemin.read_text(encoding="utf-8"):
        raise SystemExit("Revoir les ateliers d'arrière-cour")
    else:
        print("Ateliers reproduits")
    fichier = CHEMIN.with_name("saillies.csv")
    consoles = saillies(initial + list(rives_baties()) + list(logettes()))
    if a.ecrire:
        fichier.write_text(consoles, encoding="utf-8", newline="")
    elif consoles != fichier.read_text(encoding="utf-8"):
        raise SystemExit("Vérifier les saillies des hauteurs")
    else:
        print("Alignements reproduits")


if __name__ == "__main__":
    main()
