"""Objets des salles de repos. Tous les décors sont des interprétations de l'atelier."""

from math import sin, cos, pi, tau
from random import Random

from ensembles_blender import anneau, radial
from maillage import (
    Lot,
    V,
    X,
    Y,
    Z,
    rotation,
    BOIS,
    GRÈS,
    LAITON,
    LAMPE,
    ÉMAIL,
    FER,
    CUIVRE,
    ARDOISE,
    ÉTOFFE,
    LIMBE,
    PETALE,
    TRONC,
    VITRE,
)
from ascension_plan import AMBIANCES


def vase(o, a, profil, col, metal):
    for i, ((h, r), (k, u)) in enumerate(zip(profil, profil[1:])):
        o.fut(a + Y * h, a + Y * k, r, u, col, ÉMAIL, n=20, cap=False)
        if i in (0, 2, 4, 6):
            anneau(o, a + Y * k, X, Z, u, 0.025, metal, LAITON, 24)


def signature(o, n):
    _, pierre, teinte, orfin, _ = AMBIANCES[n - 1]
    r = Random(18910 + n)
    for h, u, a, b, c, m in [
        (-0.042, 0.157, 1.14, 1.12, "344456", ARDOISE),
        (0.157, 0.246, 1.06, 1.06, orfin, LAITON),
        (0.222, 0.588, 0.989, 0.852, pierre, GRÈS),
        (0.57, 0.705, 1.021, 1.068, "ad9c84", GRÈS),
        (0.697, 0.737, 0.972, 0.977, "263753", ÉMAIL),
    ]:
        o.fut(Y * h, Y * u, a, b, c, m, 12, nuance=0.109, angle=pi / 12)
    for j in range(12):
        u, _, a = rotation(j * pi / 6)
        o.bloc(u * 0.918 + Y * 0.399, (0.104, 0.243, 0.129), orfin, LAITON, (u, Y, a))
        o.boule(u * 0.967 + Y * 0.41, (0.07, 0.072, 0.062), teinte, LAMPE, 6, 3)
    p = Y * 0.739
    if n in (2, 9):
        for i in range(2 if n == 2 else 3):
            rayon = 0.898 - 0.215 * i
            a = p + Y * (0.378 + i * 0.657)
            o.fut(a - Y * 0.486, a, 0.141, 0.231, pierre, GRÈS, 12)
            o.fut(a - Y * 0.17, a, 0.424, rayon, "668b9e", ÉMAIL, 24)
            anneau(o, a, X, Z, rayon, 0.042, orfin, LAITON, 24)
            o.fut(a, a + Y * 0.009, rayon - 0.018, rayon - 0.018, "538fbd", VITRE, 24)
            for k in range(5 + i):
                u = radial(k * tau / (5 + i) + n)
                if i:
                    o.courbe(
                        [a + u * rayon, a + u * (rayon + 0.09) - Y * 0.14, a + u * (rayon + 0.11) - Y * 0.651],
                        0.029,
                        teinte,
                        LAMPE,
                        5,
                    )
                else:
                    o.boule(a + u * 0.44, (0.149, 0.035, 0.186), "719d76", LIMBE)
        if n == 2:
            for j in range(8):
                t = a + radial(j * pi / 4) * 0.43
                o.fut(t, t + Y * (0.72 + 0.294 * sin(j * 1.41)), 0.087, 0.012, "b9d1da", ÉMAIL, 6)
            anneau(o, a + Y * 0.558, X, Y, 0.481, 0.072, orfin, LAITON, 34)
            o.boule(a + Y * 0.573, (0.178, 0.167, 0.165), teinte, LAMPE)
    if n in (3, 17):
        for i in range(7):
            t = p if i == 0 else p + radial(i * pi / 3) * 0.708
            a = t + Y * (1.73 if i == 0 else 0.449 + 0.331 * (i % 3))
            o.fut(t, a, 0.127, 0.072, "775648", FER, 8)
            o.fut(a - Y * 0.147, a, 0.122, 0.29, orfin, CUIVRE, 12)
            if n == 3:
                for j in range(7):
                    b = a + radial(j * tau / 7) * 0.127
                    o.courbe(
                        [b, b + Y * 0.22, b + Y * r.uniform(0.34, 0.693) + X * 0.058],
                        [0.093, 0.082, 0.01],
                        teinte,
                        LAMPE,
                        7,
                    )
            else:
                o.fut(a, a + Y * 0.552, 0.223, 0.181, "ffd398", LAMPE, 8)
                for k in range(4):
                    b = a + radial(k * pi / 2) * 0.24
                    o.poutre(b, b + Y * 0.551, 0.034, orfin, FER)
                o.fut(a + Y * 0.551, a + Y * 0.778, 0.272, 0.032, pierre, ÉMAIL, 8)
            anneau(o, t + Y * 0.274, X, Z, 0.149, 0.036, orfin, LAITON, 10)
    if n in (4, 12, 15):
        for j in range(9):
            u, _, a = rotation(j * 2.39)
            h = r.uniform(1.25, 2.29)
            t = p + u * 0.29
            pts = [
                t + u * (0.458 * sin(f * pi * 0.62)) + a * 0.19 * sin(6.0 * f) + Y * h * f
                for f in (0, 0.25, 0.5, 0.75, 1.0)
            ]
            o.courbe(pts, [0.135, 0.098, 0.067, 0.039, 0.017], "633e35", TRONC, n=7, lisser=True)
            for k, b in enumerate(pts[1:]):
                for s in (-1, 1):
                    q = b + a * s * 0.244 + Y * 0.09
                    if n == 15:
                        o.fut(b, q, 0.091, 0.012, orfin, CUIVRE, 6)
                    else:
                        o.face(
                            [b, q + u * 0.139, q + a * s * 0.163 + Y * 0.096, q - u * 0.139],
                            r.choice(["587844", "71a376", "7c9555"]),
                            LIMBE,
                        )
            t = pts[-1]
            for i in range(7):
                b = t + 0.143 * radial(i * tau / 7) + Y * (0.204 if n == 4 else 0.099)
                o.boule(b, (0.129, 0.207 if n == 4 else 0.102, 0.116), teinte if i % 2 else orfin, PETALE, 5, 3)
            o.boule(t + Y * 0.127, (0.114, 0.112, 0.123), teinte, LAMPE, 7, 4)
        if n == 4:
            o.fut(p, p + Y * 0.846, 0.251, 0.151, "835338", TRONC, 7)
        if n == 15:
            anneau(o, p + Y * 1.616, X, Y, 1.04, 0.046, orfin, LAITON, 38)
    if n in (5, 8, 16):
        for i in range(9):
            u, _, w = rotation(i * pi / 4)
            t = p + u * (0.69 if i < 8 else 0.003)
            a = t + (u * 0.253 if i < 8 else V((0, 0, 0))) + Y * (r.uniform(0.56, 1.56) if i < 8 else 2.094)
            col = r.choice([teinte, "bbc3e4", "869abb", pierre])
            o.fut(t, a, 0.207, 0.19, col, ÉMAIL, 6, nuance=0.37)
            o.fut(a, a + Y * 0.413, 0.19, 0.018, teinte, VITRE, 6)
            anneau(o, a - Y * 0.186, X, Z, 0.209, 0.029, orfin, LAITON, 9)
            if n == 16:
                for s in (-1, 1):
                    b = a - Y * 0.45
                    o.fut(b, b + Y * 0.431 + w * s * 0.313, 0.062, 0.015, "acdfff", VITRE, 5)
        if n == 5:
            for s in (-1, 1):
                a = p + X * 0.647 * s + Y * 1.38 + Z * 0.398
                o.boule(a, (0.349, 0.99, 0.126), teinte, ÉMAIL, 10, 7)
                anneau(o, a, X, Y, 0.35, 0.056, orfin, LAITON, 34, rayon_v=1.02)
        elif n == 8:
            for j in range(3):
                anneau(o, p + Y * (1.02 + 0.18 * j), X, Z, 0.991, 0.033, orfin, LAITON, 32)
    if n in (6, 13, 19):
        q = p + Y * 1.345
        for s in (-1, 1):
            t = p + s * X * 0.944
            o.fut(t, t + Y * 1.371, 0.087, 0.054, orfin, LAITON, 8)
        for k in range(3):
            u = X * cos(k * 0.78) + Z * sin(k * 0.78)
            anneau(o, q, u, Y, 0.979 - k * 0.091, 0.052, orfin, LAITON, 42)
        for j in range(16):
            u = X * cos(j * pi / 8) + Y * sin(j * pi / 8)
            o.fut(q + u * 0.913, q + u * 1.04, 0.034, 0.057, teinte, ÉMAIL, 7)
        if n == 13:
            t = q + Y * 0.951
            o.poutre(t, t - Y * 1.509 + X * 0.318, 0.061, orfin, LAITON)
            o.boule(t - Y * 1.519 + X * 0.318, (0.308, 0.291, 0.227), teinte, LAMPE, 14, 7)
        if n == 6:
            o.boule(q, (0.366, 0.378, 0.359), teinte, LAMPE, 16, 8)
            for j in range(6):
                a = j * tau / 6
                o.boule(q + radial(a) * 0.681, (0.114, 0.12, 0.111), orfin, LAITON, 9, 4)
            anneau(o, q, X, Z, 0.682, 0.027, orfin, LAITON, 38)
        if n == 19:
            o.boule(q, (0.732, 0.732, 0.31), "2f3555", ÉMAIL, 20, 8)
            anneau(o, q + Z * 0.24, X, Y, 0.648, 0.067, teinte, LAMPE, 42)
            o.boule(q + X * 0.17 + Z * 0.345, (0.628, 0.624, 0.247), "191b3b", FER, 18, 8)
    if n == 7:
        for s in (-1, 1):
            t = p + s * X * 0.853
            o.fut(t, t + Y * 2.299, 0.124, 0.091, "715745", BOIS)
        o.bloc(p + Y * 2.29, (2.21, 0.288, 0.351), "775339", BOIS)
        vase(
            o,
            p + Y * 0.497,
            [(0, 0.743), (0.146, 0.72), (0.303, 0.613), (0.989, 0.469), (1.322, 0.301), (1.405, 0.098)],
            "b37938",
            orfin,
        )
        o.boule(p + Y * 0.432, (0.18, 0.18, 0.18), orfin, LAITON)
        anneau(o, p + Y * 1.997, X, Y, 0.199, 0.063, orfin, LAITON, 18)
    if n in (10, 18):
        for i in range(7):
            u = radial(pi / 2 + (i - 3) * 0.438)
            t = p + u * 0.651
            a = t + Y * (2.371 - abs(i - 3) * 0.216)
            o.fut(t, a, 0.071, 0.061, "795436", BOIS, 7)
            o.boule(a + Y * 0.148, (0.089, 0.181, 0.097), orfin, LAITON)
            if n == 18:
                o.fut(p + Y * 0.341, a, 0.031, 0.087, teinte, LAMPE, 7)
            else:
                b = a + X * 0.49
                o.poutre(a - X * 0.166, b, 0.062, orfin, LAITON)
                o.face([a, b, b - Y * 1.323, a - Y * 1.521], ["874134", "436884", "8a5836"][i % 3], ÉTOFFE)
                o.boule(a + X * 0.22 + Z * 0.055 - Y * 0.42, (0.134, 0.221, 0.042), orfin, LAITON)
    if n == 11:
        for j in range(4):
            q = p + Y * j * 0.512
            o.bloc(q, (1.673, 0.094, 1.121), "704734", BOIS)
            for s in (-1, 1):
                o.bloc(q + s * X * 0.81 + Y * 0.247, (0.088, 0.514, 0.984), "664632", BOIS)
            for k in range(12):
                h = r.uniform(0.31, 0.459)
                t = q + X * (k - 5.5) * 0.12 + Y * (h * 0.5 + 0.054)
                o.bloc(t, (0.114, h, 0.787), r.choice(["65302a", "314458", "476254", "a56542"]), ÉTOFFE)
                o.bloc(t + Y * 0.087, (0.116, 0.034, 0.795), orfin, LAITON)
        o.bloc(p + Y * 2.054, (1.892, 0.12, 1.17), "775138", BOIS)
    if n == 14:
        for j in range(4):
            q = p + radial(j * tau / 3) * (0.737 if j < 3 else 0)
            k = 0.54 if j < 3 else 1.21
            vase(
                o,
                q,
                [
                    (u * k, v * k)
                    for u, v in [
                        (0, 0.25),
                        (0.19, 0.198),
                        (0.69, 0.46),
                        (1.01, 0.471),
                        (1.21, 0.298),
                        (1.338, 0.171),
                        (1.691, 0.181),
                        (1.749, 0.238),
                    ]
                ],
                teinte if j % 2 else "e5dfc2",
                orfin,
            )
            for s in (-1, 1):
                anneau(
                    o,
                    q + X * 0.367 * s * k + Y * 1.211 * k,
                    X,
                    Y,
                    0.188 * k,
                    0.036,
                    orfin,
                    LAITON,
                    19,
                    rayon_v=0.31 * k,
                )


def modeles():
    lots = []

    def modele(nom):
        o = Lot(nom, groupe="Formes")
        lots.append(o)
        return o

    from ouvrages_tour import travee, pavement, niche, herbier, atelier, plafond, contrefort

    for i in range(7):
        travee(modele("Travee" + str(i)), i)
        plafond(modele("Plafond" + str(i)), i)
        contrefort(modele("Contrefort" + str(i)), i)
        pavement(modele("Mosaique" + str(i)), i)
        niche(modele("Panneau" + str(i)), i)
    for i in (4, 12, 15):
        herbier(modele("Jardin" + str(i)), i)
    atelier(modele("Pupitre"))
    for n in range(2, 21):
        signature(modele("Signature" + str(n)), n if n != 20 else 7)
    for i in range(3):
        o = modele("Banc" + str(i))
        col = ["497086", "7d4037", "44675f"][i]
        o.bloc(Y * 0.31, (2.217, 0.46, 0.78), "6e7989", GRÈS)
        o.bloc(Y * 0.587, (2.431, 0.174, 0.925), "b6a48b", GRÈS)
        o.bloc(Y * 0.938 - Z * 0.354, (2.393, 0.77, 0.186), "667187", GRÈS)
        for s in (-1, 1):
            t = X * 1.107 * s
            o.bloc(t + Y * 0.42, (0.263, 0.981, 0.991), "827d72", GRÈS)
            o.bloc(t + Y * 0.936, (0.344, 0.116, 1.097), "a9874b", LAITON)
        o.fut(Y * 0.812 - X * 0.921, Y * 0.812 - X * 0.171, 0.149, 0.143, col, ÉTOFFE, 16)
        for x in (-0.761, -0.348):
            anneau(o, X * x + Y * 0.812, Y, Z, 0.145, 0.028, "b88b54", CUIVRE, 16)
        o.boule(Y * 0.896 + X * 0.54, (0.344, 0.321, 0.228), col, ÉTOFFE, 10, 6)
        o.bloc(X * 0.54 + Y * 0.967 + Z * 0.193, (0.476, 0.214, 0.089), "875132", BOIS)
        o.bloc(X * 0.54 + Y * 0.874 + Z * 0.248, (0.097, 0.113, 0.039), "dabc69", LAITON)
    for i in range(4):
        o = modele("Suspendu" + str(i))
        c = ["77d4e5", "f2a75a", "dbc6ed", "b2daa3"][i]
        for j in range(4 + i):
            a = tau * j / (4 + i)
            t = radial(a)
            o.poutre(t * 1.21, Y * -0.68 + t * 0.891, 0.063, "846a45", CUIVRE)
            o.fut(t * 0.892 - Y * 1.073, t * 0.892 - Y * 0.691, 0.072, 0.15, c, LAMPE, 7)
            o.fut(t * 0.892 - Y * 0.71, t * 0.892 - Y * 0.55, 0.191, 0.054, "a88153", LAITON, 8)
        anneau(o, Y * -0.68, X, Z, 0.887, 0.061, "a88056", LAITON, 32)
        o.boule(-Y * 0.43, (0.33, 0.476, 0.32), c, ÉMAIL, 12, 6)
    return lots
