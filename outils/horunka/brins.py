"""Petites surfaces d'un mètre carré. Les UV portent le pied commun à toute la tige."""

from math import cos, sin, pi, tau
import random

from maillage import X, Y, Z, Lot, rotation, melange, BRIN, TIGE, GRAIN


def ruban(m, origine, points, largeurs, cote, tons, code, hauteur):
    """Largeur décroissante. La courbure et la torsion existent avant le vent."""
    rr = (origine.x, origine.z)

    def ajout(p, couleurs):
        m.face(
            p,
            mat=code,
            uv=[rr] * len(p),
            vent=[max(0.0, min(1.0, q.y / hauteur)) for q in p],
            tons=couleurs,
        )

    a = points[0] - cote[0] * largeurs[0]
    b = points[0] + cote[0] * largeurs[0]
    for j in range(1, len(points)):
        if largeurs[j] < 1.0e-6:
            ajout([a, b, points[j]], [tons[j - 1], tons[j - 1], tons[j]])
        else:
            c = points[j] - cote[j] * largeurs[j]
            d = points[j] + cote[j] * largeurs[j]
            ajout([a, b, d, c], [tons[j - 1], tons[j - 1], tons[j], tons[j]])
            a, b = c, d


def racines(rng, cote):
    for i in range(cote):
        for j in range(cote):
            yield ((i + rng.random()) / cote - 0.5) * X + ((j + rng.random()) / cote - 0.5) * Z


def prairie(mat, nom, cote, resolution):
    rng = random.Random(3101 + cote)
    m = Lot("Modele_" + nom, groupe="Pépinière")
    for p in racines(rng, cote):
        hauteur = rng.uniform(0.076, 0.279) * (1.0 + 0.26 * sin(p.x * 8.0 + p.z * 6.0))
        if rng.random() < 0.077:
            hauteur *= 1.477
        penche = rng.uniform(0.225, 1.083)
        u, _, v = rotation(rng.uniform(-pi, pi) + p.x * 0.76)
        largeur = rng.uniform(0.006, 0.0113)
        torsion = rng.uniform(-1.3, 1.3)
        ton = rng.choice(["a6bd3d", "789d32", "b6c452", "92b937", "9cbe34", "80a133", "c5bf49"])
        etapes = [i / resolution for i in range(resolution + 1)]
        ruban(
            m,
            p,
            [
                p
                + Y * (hauteur * (t - 0.217 * t * t * penche) - 0.022)
                + u * penche * hauteur * t * t * 0.72
                for t in etapes
            ],
            [largeur * (1.0 - t * t) for t in etapes],
            [v * cos(t * torsion) + u * sin(t * torsion) for t in etapes],
            [melange(ton, 0.366 + 0.791 * t) for t in etapes],
            BRIN,
            hauteur,
        )
    m.finir(mat)


def grain(m, p, q, t, rad, ton):
    """Épillet en cuiller avec barbe. L'assombrissement entre les grains est modelé."""
    u, _, v = rotation(t)
    h = q + u * 0.013 + Y * 0.018
    a, b = q - v * rad, q + v * rad
    pointe = q + u * 0.018 + Y * 0.044
    o = (p.x, p.z)
    poids = 0.916
    m.face(
        [a, h, pointe, b],
        ton,
        GRAIN,
        [o] * 4,
        poids,
        tons=[melange(ton, 0.531), ton, melange(ton, 1.37), melange(ton, 0.76)],
    )
    m.face([a, b, h - 0.007 * u + 0.008 * Y, pointe], melange(ton, 0.84), GRAIN, [o] * 4, poids)
    m.face(
        [pointe - 0.0016 * v, pointe + 0.0016 * v, pointe + 0.065 * Y + 0.017 * u],
        "ffe294",
        GRAIN,
        [o] * 3,
        0.937,
    )


def froment(mat, nom, cote, fin):
    rng = random.Random(740 + cote)
    m = Lot("Modele_" + nom, groupe="Pépinière")
    for p in racines(rng, cote):
        hauteur = rng.uniform(0.763, 1.039)
        u, _, v = rotation(rng.uniform(0, tau))
        penche = rng.uniform(0.015, 0.178)
        epi = p + hauteur * Y + penche * u
        teinte = rng.choice(["deb354", "e9b957", "edbf69", "ffda84", "e8c35e"])
        for lateral in [u, v]:
            ruban(
                m,
                p,
                [p - 0.063 * Y, p + Y * 0.419 + 0.021 * u, epi, epi + Y * 0.144 + u * 0.034],
                [0.0039, 0.0038, 0.0032, 0.0023],
                [lateral] * 4,
                ["805323", "c9953e", teinte, teinte],
                TIGE,
                hauteur + 0.168,
            )
        for j in range(3 if fin else 2):
            c, _, d = rotation(rng.uniform(0, tau))
            a = p.lerp(epi, 0.184 + j * 0.222) + u * (0.009 - j * 0.012)
            longueur = rng.uniform(0.125, 0.293)
            ruban(
                m,
                p,
                [
                    a,
                    a + Y * 0.139 + c * 0.059,
                    a + Y * 0.195 + c * (longueur * 0.619),
                    a + Y * 0.078 + c * longueur,
                ],
                [0.004, 0.011, 0.008, 0.0],
                [d, d, (u * 0.417 + d).normalized(), c],
                ["a26d26", "d99e38", teinte, "edc672"],
                TIGE,
                hauteur + 0.155,
            )
        sens = rng.uniform(0.0, pi)
        for j in range(10 if fin else 7):
            t = j / (10.0 if fin else 7.0)
            q = epi + Y * (t * 0.138) + u * (0.034 * t**1.296)
            grain(m, p, q, sens + j * 2.39, 0.012 * (1.0 - 0.36 * t), melange(teinte, 0.748 + 0.495 * t))
    m.finir(mat)


def tapis(mat):
    prairie(mat, "Pousse", 9, 2)
    prairie(mat, "Prairie", 15, 3)
    prairie(mat, "Drue", 23, 4)
    froment(mat, "Seigle", 10, False)
    froment(mat, "Froment", 15, True)
