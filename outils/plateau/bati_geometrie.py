"""Transférer les maillages GLB sur les axes de marche sans moteur graphique.

Vérification complémentaire de la collision dans le moteur. Le premier rejet
est conservatif sur Y. Une marge insuffisante déclenche le découpage du
triangle aux hauteurs du pied et du haut du volume de passage.
"""

from argparse import ArgumentParser
from collections import defaultdict
from math import sin, cos, floor
from pathlib import Path
import zlib

import numpy as np

from bati import altitudes
from bati_plan import OFF, RACINE, modele, plan
from bati_controle import trajets, echantillon
from terrain import Terrain, N, ORIGINE, PAS, triangle as cote_eau
from surfaces import surfaces


def lire(path, *, matieres=None):
    for nom, pts, idx, nature in surfaces(path):
        if nom.split("_")[0] in ("Serre", "Oratoire", "Palais", "Eglise", "Basilique", "Horloge"):
            # UV2.x = type de surface. La vitre 6 projette des pièces de
            # maisons. Les grandes baies de ces édifices n’en reçoivent pas.
            if np.any(np.isclose(nature, 6.0)):
                raise ValueError(f"{nom} · pièce d’habitation dans une baie monumentale")
        # Les contrôles d'un assemblage mixte peuvent demander les matières
        # de quelques prototypes, sans charger celles de toutes les banques.
        if matieres is not None and nom in matieres:
            matieres[nom] = nature[idx]
        triangles = pts[idx]
        yield nom, (triangles.min(axis=1), triangles.max(axis=1), triangles)


def distance2(q, tri):
    """Distance entre des points et la projection horizontale des triangles."""
    sens = []
    d = np.full(len(q), np.inf)
    for i in range(3):
        a, b = tri[:, i, :], tri[:, (i + 1) % 3, :]
        v = b - a
        u = q - a
        sens.append(u[:, 0] * v[:, 1] - u[:, 1] * v[:, 0])
        t = np.clip((u * v).sum(axis=1) / np.maximum(1e-14, (v * v).sum(axis=1)), 0.0, 1.0)
        w = u - t[:, None] * v
        d = np.minimum(d, (w * w).sum(axis=1))
    cote = np.asarray(sens)
    d[(cote.min(axis=0) > 0) | (cote.max(axis=0) < 0)] = 0
    return d


def portion(triangle, pied, tete):
    """Découper le triangle entre deux horizontales puis en projeter l'éventail."""
    polygone = list(triangle)
    for sens, hauteur in ((1, pied), (-1, tete)):
        if not polygone:
            break
        bord = []
        a = polygone[-1]
        for b in polygone:
            a_dedans = sens * (a[1] - hauteur) >= 0
            b_dedans = sens * (b[1] - hauteur) >= 0
            if a_dedans != b_dedans:
                bord.append(a + (b - a) * ((hauteur - a[1]) / (b[1] - a[1])))
            if b_dedans:
                bord.append(b)
            a = b
        polygone = bord
    for k in range(1, len(polygone) - 1):
        yield np.asarray([polygone[0], polygone[k], polygone[k + 1]])[:, [0, 2]]


def mesurer(points, tri, candidats):
    """La projection totale d'une console peut recouvrir un point situé sous l'auvent."""
    q, formes, indices = [], [], []
    for k in candidats:
        x, y, z = points[k]
        for face in portion(tri[k], y + 0.115, y + 2.21):
            formes.append(face)
            q.append([x, z])
            indices.append(k)
    if not formes:
        return np.inf, None
    d2 = distance2(np.asarray(q), np.asarray(formes))
    r = int(np.argmin(d2))
    return d2[r], indices[r]


def temoins():
    """La console laisse le passage. Une face horizontale à mi-hauteur le ferme."""
    oeil = np.zeros((1, 3))
    for triangle, distance in [
        ([(-1, 1.8, -1), (-1, 1.8, 1), (1, 6, 0)], 1 - 2 * (2.21 - 1.8) / (6 - 1.8)),
        ([(-1, 1.8, -1), (-1, 1.8, 1), (1, 1.8, 0)], 0),
        ([(-1, 0, -1), (-1, 0, 1), (1, 0, 0)], np.inf),
        ([(-1, 3, -1), (-1, 3, 1), (1, 3, 0)], np.inf),
        ([(0, 0, 0), (0, 4, 0), (0, 0, 0)], 0),
        ([(-0.7, -1, 0), (-0.7, 3, 0), (-0.7, 2, 1)], 0.7),
    ]:
        mesure, _ = mesurer(oeil, np.asarray([triangle], dtype=float), [0])
        if not np.isclose(np.sqrt(mesure), distance):
            raise ValueError(f"Découpage incorrect du témoin {triangle}")


def contact_facades(poses, table):
    """Portes et vitrines à hauteur d'œil, même en butée contre le mur.

    Le volume du joueur s'arrête à 31 cm. Les 5,4 cm de la caméra avant
    doivent rester libres. La bande de mesure de 24 cm couvre le dévers
    du sol. Le test vise les travées droites et s'arrête avant les angles.
    """
    par_modele = defaultdict(list)
    bas, haut = 1.55, 1.79
    for p in poses:
        if p.nom.startswith(("Rue", "Cite")) or p.nom in {"Armes", "Auberge", "Occasion"}:
            par_modele[modele(p.nom, 0)].append(p)
    maximum = (-1.0, "")
    total = 0
    for nom, groupe in par_modele.items():
        imin, imax, _ = table[nom]
        _, _, largeur, profondeur, *_ = groupe[0].obstacles[0]
        sx, _, sz = groupe[0].echelle
        x = largeur * 0.5 / sx - 0.62
        z = profondeur * 0.5 / sz
        e = np.asarray([p.echelle for p in groupe])
        possibles = (
            (imax[:, 0] > -x)
            & (imin[:, 0] < x)
            & (imax[:, 2] > z)
            & (imax[:, 1] > bas / e[:, 1].max())
            & (imin[:, 1] < haut / e[:, 1].min())
        )
        # Pour chaque tranche verticale de triangles prendre le plus
        # saillant, puis vérifier sa portée sur les échelles réelles.
        essais = np.zeros(len(groupe), dtype=float)
        for a, b in zip(imin[possibles], imax[possibles]):
            concernes = (a[1] * e[:, 1] < haut) & (b[1] * e[:, 1] > bas)
            essais = np.maximum(essais, np.where(concernes, (b[2] - z) * e[:, 2], 0))
        total += len(groupe)
        i = int(np.argmax(essais))
        maximum = max(maximum, (float(essais[i]), nom + " " + groupe[i].origine))
    marge = 0.31 - maximum[0]
    print(
        f"{total} façades, distance minimale estimée de l’œil aux décors en butée {marge:.3f} m · {maximum[1]}"
    )
    if not total or marge < 0.054:
        raise ValueError(f"Caméra trop proche du décor de façade · {maximum[1]}")


def contact_perron(poses, table, terrain):
    """Relire les pavés du pont sur la grille active, de la rive à la fin de pente."""
    p = next(p for p in poses if p.nom == "Court1")
    x, z = p.x + OFF[0], p.z + OFF[1]
    h = terrain.altitude(x, z)
    mesures = []
    for lod in range(3):
        triangles = table[modele(p.nom, lod)][2].astype(float)
        points = np.concatenate([triangles.reshape(-1, 3), triangles.mean(axis=1)])
        # Laisser le dernier joint avec le palier horizontal aux grosses
        # pierres de bordure qui possèdent leur propre épaisseur enterrée.
        points = points[points[:, 0] < -8.42]
        if not len(points):
            raise ValueError(f"{p.nom} · pavage de la rive absent au niveau {lod}")
        mesures.append(h + points[:, 1] - terrain.altitude(x + points[:, 0], z + points[:, 2]))
    d = np.concatenate(mesures)
    print(f"Perron est, {len(d)} sondes, écarts au sol de {1000 * d.min():.2f} à {1000 * d.max():.2f} mm.")
    if not np.all((d > 0.0055) & (d < 0.0325)):
        raise ValueError("Le calage du perron de Tolbana est à revoir sur le relief courant")


def contact_vannes(poses, terrain, dossier):
    """Les pointes obliques du chenal doivent rester couvertes derrière les herses."""
    p = next(p for p in poses if p.nom == "Porte2")
    grille = np.frombuffer(zlib.decompress((dossier / "plateau_eau.bin").read_bytes()), "<f4").reshape(
        N + 1, N + 1
    )
    # Pas de 10 cm jusqu'au dos des vantaux. L'eau est libre au-delà, côté rivière.
    u, v = np.meshgrid(np.linspace(-38, 32, 701), np.linspace(-25.5, 25.5, 511))
    x, z = p.local(u.ravel(), v.ravel())
    eau = cote_eau(grille, (x + OFF[0] - ORIGINE[0]) / PAS, (z + OFF[1] - ORIGINE[1]) / PAS)
    humide = eau > terrain.altitude(x + OFF[0], z + OFF[1])
    if not np.any(humide & (v.ravel() > 0)) or not np.any(humide & (v.ravel() < 0)):
        raise ValueError("Seuil est, il manque une extrémité de rivière.")
    x, z = x[humide], z[humide]
    nu = np.ones(len(x), bool)
    for a, b, w, d, t, _, _ in p.obstacles:
        dx, dz = x - a, z - b
        if d:
            couvert = (abs(cos(t) * dx + sin(t) * dz) < w / 2) & (abs(-sin(t) * dx + cos(t) * dz) < d / 2)
        else:
            # Cercle inscrit dans le plus grossier des tambours à douze pans.
            couvert = dx * dx + dz * dz < (w * cos(np.pi / 12) * 0.5) ** 2
        nu &= ~couvert
    if np.any(nu):
        raise ValueError(f"Seuil est, eau découverte à ({x[nu][0]:.2f}, {z[nu][0]:.2f}).")
    print(f"Seuil est, {u.size} sondes, {len(x)} sous les deux têtes du chenal, aucune pointe à découvert.")


def parement_galerie(table):
    """Les deux tympans de la voûte sur la route est doivent regarder vers l'extérieur."""
    total = 0
    for lod in range(3):
        triangles = table[modele("Porte2", lod)][2]
        for x, sens in [(-37.84, -1), (-17.36, 1)]:
            limite = (np.abs(triangles[:, :, 0] - x) < 0.004).all(axis=1)
            limite &= (triangles[:, :, 1].min(axis=1) > 3.53) & (triangles[:, :, 1].max(axis=1) < 7.391)
            limite &= (triangles[:, :, 2].min(axis=1) > -15.704) & (triangles[:, :, 2].max(axis=1) < -0.179)
            tri = triangles[limite]
            normale = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])[:, 0]
            aire = sens * normale.sum() * 0.5
            if not (23.5 < aire < 24.75) or np.any(sens * normale <= 0):
                raise ValueError(f"Seuil est, face inversée ou manquante vers {x} au niveau {lod}")
            total += len(tri)
    print(f"Galerie est, {total} triangles des deux tympans orientés vers l'extérieur.")


def contact_rose(poses, table, terrain):
    p = next(p for p in poses if p.nom == "Rose")
    x, z = p.x + OFF[0], p.z + OFF[1]
    h = terrain.altitude(x, z)
    mesures = []
    for lod in range(3):
        points = table[modele("Rose", lod)][2].reshape(-1, 3)
        dessus = points[points[:, 1] > 0.005]
        mesures.append(h + dessus[:, 1] - terrain.altitude(x + dessus[:, 0], z + dessus[:, 2]))
    d = np.concatenate(mesures)
    if not np.all((d > 0.005) & (d < 0.041)):
        raise ValueError("Écart du médaillon de la pointe au pavage")
    print(f"Pointe, {len(d)} sondes du médaillon, de {1000 * d.min():.2f} à {1000 * d.max():.2f} mm.")


def contact_charroi(poses, niveaux, table, terrain):
    """Vérifier le bandage de chaque roue dans les trois maillages réellement exportés."""
    appuis = []
    for i, p in enumerate(poses):
        if p.nom not in ("Chariot", "Roulotte"):
            continue
        for lod in range(3):
            sommets = table[modele(p.nom, lod)][2].reshape(-1, 3)
            for dx in (-1.912, 1.912):
                for dz in (-1.426, 1.426):
                    pied = sommets[(abs(sommets[:, 0] - dx) < 0.14) & (abs(sommets[:, 2] - dz) < 0.147)]
                    if not pied.size:
                        raise ValueError(f"{p.nom} · roue absente au relais {lod}")
                    jante = pied[pied[:, 1] < pied[:, 1].min() + 0.0005]
                    x, z = p.local(jante[:, 0], jante[:, 2])
                    sol = terrain.altitude(x + OFF[0], z + OFF[1])
                    d = jante[:, 1] * p.echelle[1] + niveaux[i] - sol
                    if min(d) < -0.091 or max(d) > 0.001:
                        raise ValueError(f"{p.nom} · appui de roue hors tolérance au relais {lod} · {d}")
                    appuis.append(float(d.mean()))
    if len(appuis) != 24:
        raise ValueError("Nombre de roues à vérifier inattendu")
    print(f"Charroi, {len(appuis)} appuis, de {min(appuis) * 1000:.2f} à {max(appuis) * 1000:.2f} mm.")


def pignon_rue_40(poses, niveaux, table, terrain):
    """Les quatre arêtes du volume principal doivent traverser le sol, même au loin."""
    i = next(i for i, p in enumerate(poses) if p.origine == "E22081")
    p = poses[i]
    pieds = []
    for lod in range(3):
        sommets = table[modele(p.nom, lod)][2].reshape(-1, 3)
        for u in (-8.32, 8.32):
            for v in (-5.12, 5.12):
                coin = sommets[(abs(sommets[:, 0] - u) < 0.012) & (abs(sommets[:, 2] - v) < 0.012)]
                if not coin.size:
                    raise ValueError(f"{p.origine} · angle absent au relais {lod}")
                x, z = p.local(u, v)
                h = terrain.altitude(x + OFF[0], z + OFF[1]) - niveaux[i]
                d = coin[:, 1] * p.echelle[1] - h
                if d.min() > -0.25 or d.max() < 2.0:
                    raise ValueError(f"{p.origine} · fondation interrompue au relais {lod}")
                pieds.append(-d.min())
    print(f"Rue 40, {len(pieds)} angles de façade testés, enfouissement minimum {min(pieds):.3f} m.")


def verifier(jeu):
    temoins()
    table = {}
    for path in (jeu / "art").glob("bati-*.glb"):
        table.update(lire(path))
    poses = plan()
    contact_facades(poses, table)
    niveaux = altitudes(poses)
    terrain = Terrain()
    contact_charroi(poses, niveaux, table, terrain)
    pignon_rue_40(poses, niveaux, table, terrain)
    contact_perron(poses, table, terrain)
    contact_vannes(poses, terrain, jeu / "monde")
    parement_galerie(table)
    contact_rose(poses, table, terrain)
    # Grille de proximité indépendante du découpage de rendu.
    pas = 32
    lots = defaultdict(list)
    for i, p in enumerate(poses):
        d = p.rayon + 4
        for u in range(floor((p.x - d) / pas), floor((p.x + d) / pas) + 1):
            for v in range(floor((p.z - d) / pas), floor((p.z + d) / pas) + 1):
                lots[u, v].append(i)
    intersections = []
    axes = 0
    total = 0
    cascades = 0
    decoupes = 0
    for nom, marge, piste in trajets():
        pts = echantillon(piste, 0.50)
        # 44 cm incluent le rayon de la capsule et le demi-pas d'échantillonnage.
        rayon = min(marge, 0.75)
        hauteur = terrain.altitude(pts[:, 0] + OFF[0], pts[:, 1] + OFF[1]).astype(float)
        grille = np.floor(pts / pas).astype(int)
        limites = np.r_[0, np.flatnonzero(np.any(np.diff(grille, axis=0), axis=1)) + 1, len(pts)]
        axes += 1
        total += len(pts)
        for a, b in zip(limites, limites[1:]):
            for k in lots[tuple(grille[a])]:
                p = poses[k]
                dx, dz = pts[a:b, 0] - p.x, pts[a:b, 1] - p.z
                proches = np.flatnonzero(dx * dx + dz * dz < (p.rayon + 2) ** 2)
                if not len(proches):
                    continue
                c, s = cos(p.angle), sin(p.angle)
                x = dx[proches] * c + dz[proches] * s
                z = dz[proches] * c - dx[proches] * s
                h = hauteur[a + proches] - niveaux[k]
                sx, sy, sz = p.echelle
                for n in range(3):
                    imin, imax, tri = table[modele(p.nom, n)]
                    cible = (
                        (imax[:, 0] >= (min(x) - rayon) / sx)
                        & (imin[:, 0] <= (max(x) + rayon) / sx)
                        & (imax[:, 2] >= (min(z) - rayon) / sz)
                        & (imin[:, 2] <= (max(z) + rayon) / sz)
                        & (imax[:, 1] > (min(h) + 0.115) / sy)
                        & (imin[:, 1] < (max(h) + 2.21) / sy)
                    )
                    if not np.any(cible):
                        continue
                    cascades += 1
                    t0, t1 = imin[cible] * p.echelle, imax[cible] * p.echelle
                    points = np.column_stack((x, h, z))
                    haut = points[:, None, :] + [rayon, 2.21, rayon]
                    bas = points[:, None, :] + [-rayon, 0.115, -rayon]
                    i, j = np.where(np.all((t1[None] > bas) & (t0[None] < haut), axis=-1))
                    if not len(i):
                        continue
                    triangles = tri[cible][j][:, :, [0, 2]] * [sx, sz]
                    d2 = distance2(np.column_stack((x[i], z[i])), triangles)
                    soupcons = np.flatnonzero(d2 < rayon * rayon)
                    if not len(soupcons):
                        continue
                    decoupes += len(soupcons)
                    minimum, r = mesurer(points[i], tri[cible][j] * p.echelle, soupcons)
                    if minimum < rayon * rayon:
                        intersections.append(
                            (
                                nom,
                                modele(p.nom, n),
                                p.x,
                                p.z,
                                pts[a + proches[i[r]]].round(2),
                                round(float(np.sqrt(minimum)), 3),
                            )
                        )
    for conflit in intersections[:25]:
        print(*conflit)
    print(
        f"{axes} axes, {total} points de contrôle, {cascades} lots géométriques proches, {decoupes} couples point/triangle découpés."
    )
    if intersections:
        raise ValueError(f"{len(intersections)} marges à vérifier sur les maillages")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--jeu", type=Path, default=RACINE / "jeu")
    verifier(parser.parse_args().jeu)
