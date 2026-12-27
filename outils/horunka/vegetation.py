"""Les modèles sont centrés au pied. Un rayon de houppier vaut une unité."""

import math
import random
from arbres import bocage
from brins import tapis

from maillage import (
    Lot,
    HERBE_FINE,
    FLEURS_SAUVAGES,
    EPI,
    POTAGER,
    CULTURE,
    CHENE_VERT,
    HETRE_VERT,
    POMMIER,
    FLORAISON,
    FOUGERE,
    Y,
    rotation,
    TRONC,
    FLEUR,
    BLANC,
    SILEX,
    melange,
)


def lot(nom):
    return Lot("Modele_" + nom, groupe="Pépinière")


def prairie(mat, rng):
    m = lot("Herbe")
    for j in range(3):
        u, _, v = rotation(j * 2.094)
        m.panneau(
            Y * 0.161 + v * 0.083, u * 0.537, Y * 0.446 + v * 0.174, "c8fa86", HERBE_FINE, 0.056, True
        )
    m.finir(mat)
    m = lot("Fleurs")
    for j in range(3):
        u, _, v = rotation(j * 2.236)
        m.panneau(
            Y * 0.191 + v * 0.033,
            u * (0.514 + j * 0.039),
            Y * (0.487 + 0.048 * j) + v * 0.117,
            BLANC,
            FLEURS_SAUVAGES if j != 2 else FLEUR,
            0.083,
            True,
        )
    m.finir(mat)
    m = lot("Ble")
    for j in range(4):
        u, _, v = rotation(j * 2.399)
        m.panneau(
            Y * 0.469 + v * 0.194, u * 1.038, Y * (1.129 + 0.046 * j) + v * 0.214, BLANC, EPI, 0.174, True
        )
    for j in range(4):
        u, _, v = rotation(j * 2.361)
        point = u * 0.241 + Y * (0.964 + 0.046 * j)
        m.panneau(point, v * 0.219, Y * 0.49 + u * 0.077, "ffebc1", POTAGER, 0.216)
    m.finir(mat)
    # Les nervures suivent les coordonnées de la feuille, y compris au niveau réduit.
    # Les géométries proches et éloignées ont même rayon et hauteur.
    for nom, n, nl, nc in (("Culture", 12, 3, 2), ("Rosette", 21, 10, 6)):
        m = lot(nom)
        for i in range(n):
            f = i / n
            u, _, v = rotation(i * 2.399 + math.sin(i) * 0.16)
            r = 0.368 - 0.251 * f
            h = 0.153 + 0.259 * math.sin(f * 2.39)
            ton = "a5bc51" if f > 0.81 else "72963d" if f > 0.5 else "497539" if i % 2 else "3e682e"
            lignes = []
            for j in range(nl + 1):
                t = j / nl
                dt = math.sin(math.pi * t)
                hauteur = h * t + (0.154 - 0.153 * f) * dt
                coeur = (r * t + 0.077 * f * dt - 0.054 * f * t**4) * u + Y * (hauteur - 0.017)
                ligne = []
                for k in range(nc + 1):
                    a = 2 * k / nc - 1
                    largeur = 0.013 + (0.157 - 0.058 * f) * math.sin(t**1.457 * 3.14) ** 0.556
                    frise = math.sin(35 * t + 11 * f + 2 * a) * 0.012 * abs(a) ** 3
                    courbe = (0.059 - 0.034 * f) * abs(a) ** 1.39 + frise
                    point = (
                        coeur + v * largeur * a + (Y * (1.0 - f) - u * f) * (t * 0.15 + 0.85 * dt) * courbe
                    )
                    point += Y * (0.016 * math.sin(5.2 * t + i) * a * t + 0.022 * t * t * math.sin(i))
                    ligne.append(
                        (
                            point,
                            (0.5 + 0.5 * a, 1.0 - t),
                            0.042 * t * t,
                            melange(ton, 0.46 + 0.61 * t + 0.14 * abs(a) + 0.21 * math.cos(i)),
                        )
                    )
                lignes.append(ligne)
            for j in range(nl):
                for k in range(nc):
                    p, uv, w, c = zip(
                        lignes[j][k], lignes[j][k + 1], lignes[j + 1][k + 1], lignes[j + 1][k]
                    )
                    m.face(p, mat=CULTURE, uv=uv, vent=w, tons=c)
        m.finir(mat)
    m = lot("Buisson")
    for j in range(12):
        u, y, v = rotation(j * 2.399)
        p = u * rng.uniform(0.21, 0.647) + Y * rng.uniform(0.295, 0.751)
        m.courbe(
            [u * 0.109 - 0.061 * Y, u * 0.206 + 0.167 * Y, p], [0.021, 0.013, 0.004], "947252", TRONC, 5
        )
        for k in range(6):
            a, _, b = rotation(j + k * 2.399)
            typ = rng.choice([CHENE_VERT, HETRE_VERT, POMMIER, FLORAISON])
            m.panneau(p + a * 0.136, b * 0.737, Y * 0.57 + a * 0.623, "daffca", typ, 0.031, True)
        m.panneau(u * 0.415 + Y * 0.194, v * 0.879, Y * 0.663, "ceff6f", FOUGERE, 0.024, True)
    m.finir(mat)
    # Une seule pierre par transformation. Les plaques de graviers s'appuient
    # individuellement sur le relief. Le shader modifie la teinte selon la position.
    m = lot("Galets")
    flanc = [
        (0.846, -0.386),
        (0.21, -0.714),
        (-0.538, -0.611),
        (-0.934, -0.137),
        (-0.746, 0.428),
        (-0.272, 0.663),
        (0.569, 0.614),
        (1.0, 0.165),
    ]
    ranges = []
    for ech, h, d in (
        (0.63, -0.44, -0.11),
        (1.0, -0.12, 0.0),
        (0.937, 0.112, 0.03),
        (0.643, 0.316, 0.012),
        (0.415, 0.383, -0.079),
    ):
        points = []
        for i, (x, z) in enumerate(flanc):
            u, _, v = rotation(0.0)
            p = u * (x * ech + d) + v * (z * ech + 0.068 * math.sin(4.3 * i + ech * 2.7))
            points.append(p + Y * (h + 0.047 * math.sin(i * 3.679 + ech * 0.64) + 0.054 * x))
        if ranges:
            bas = ranges[-1]
            j = len(ranges) - 1
            for i, a in enumerate(points):
                b = (i + 1) % len(points)
                teinte = melange(
                    "d6c6ab", (0.328, 0.629, 0.823, 0.956)[j] * (0.961 + 0.125 * math.cos(i * 3.825))
                )
                m.face([bas[i], bas[b], points[b], a], teinte, SILEX)
        ranges.append(points)
    for i, a in enumerate(ranges[-1]):
        m.face([a, ranges[-1][(i + 1) % len(flanc)], Y * 0.414], "d5c7ac", SILEX)
    m.finir(mat)

    # Litière forestière et brindilles à la base des arbres.
    m = lot("Humus")
    for i in range(19):
        u, _, v = rotation(i * 2.3999)
        p = u * rng.uniform(0.012, 0.417)
        u, _, v = rotation(rng.uniform(0, math.tau))
        h = rng.uniform(0.053, 0.133)
        a = p + Y * rng.uniform(0.005, 0.03)
        b = a + u * h
        d = a - u * h * 0.23
        ligne = [
            d,
            a + v * h * 0.27 + u * h * 0.232 + Y * 0.006,
            b,
            a - v * h * 0.28 + u * h * 0.4 + Y * rng.uniform(0.0, 0.017),
        ]
        ton = rng.choice(["7a5832", "90833a", "ad733b", "672f1d", "92813b", "b3a94a", "e3bc76"])
        m.face([ligne[0], ligne[1], ligne[2]], ton)
        m.face([ligne[0], ligne[2], ligne[3]], melange(ton, 0.72))
        if i % 5 == 1:
            m.courbe(
                [p + 0.015 * Y, p + 0.133 * u + 0.013 * Y, p + 0.267 * u + 0.05 * v + 0.016 * Y],
                [0.012, 0.011, 0.007],
                "765137",
                TRONC,
                5,
            )
    m.finir(mat)


def pepiniere(mat):
    rng = random.Random(2174)
    bocage(mat)
    tapis(mat)
    prairie(mat, rng)
