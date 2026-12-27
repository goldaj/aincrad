"""Petites pièces forgées à l’échelle réelle. La suspension suit le repère de la lumière."""

from math import sin, cos, tau, pi

from instances import Serie
from maillage import X, Y, Z, Lot, rotation, LAMPE, FER, CUIVRE, LAITON

OR = "ffd388"
FONTE = "344154"
VERDIGRIS = "42746b"
BRONZE = "b5854a"


def anneau(m, o, u, v, r, ep, ton, mat=LAITON, n=18):
    points = [o + (u * cos(tau * i / n) + v * sin(tau * i / n)) * r for i in range(n + 1)]
    m.courbe(points, [ep] * (n + 1), ton, mat, 7, False)


def luminaires(mat, lumieres, depot):
    # Un seul modèle de lanterne avec verre de couleur et cage à huit pans.
    m = Lot("Modele_Fanal", groupe="Pépinière")
    t = [
        (-0.346, 0.031, OR, LAITON),
        (-0.319, 0.042, OR, LAITON),
        (-0.291, 0.031, BRONZE, LAITON),
        (-0.279, 0.051, FONTE, FER),
        (-0.265, 0.059, FONTE, FER),
        (-0.258, 0.058, BRONZE, LAITON),
        (-0.249, 0.063, BRONZE, LAITON),
        (-0.219, 0.088, FONTE, FER),
        (-0.186, 0.151, VERDIGRIS, CUIVRE),
        (-0.179, 0.166, FONTE, FER),
        (-0.164, 0.172, FONTE, FER),
        (-0.16, 0.172, OR, LAITON),
        (-0.154, 0.17, OR, LAITON),
        (-0.147, 0.156, FONTE, FER),
        (-0.132, 0.153, FONTE, FER),
    ]
    b = [
        (0.134, 0.184, FONTE, FER),
        (0.148, 0.189, FONTE, FER),
        (0.152, 0.188, OR, LAITON),
        (0.162, 0.221, OR, LAITON),
        (0.174, 0.218, FONTE, FER),
        (0.185, 0.21, FONTE, FER),
        (0.193, 0.177, VERDIGRIS, CUIVRE),
        (0.221, 0.129, VERDIGRIS, CUIVRE),
        (0.251, 0.091, VERDIGRIS, CUIVRE),
        (0.273, 0.075, VERDIGRIS, CUIVRE),
        (0.278, 0.076, OR, LAITON),
        (0.289, 0.068, OR, LAITON),
        (0.296, 0.061, FONTE, FER),
        (0.316, 0.053, FONTE, FER),
        (0.319, 0.049, BRONZE, LAITON),
        (0.331, 0.043, OR, LAITON),
    ]
    for profil in (t, b):
        for j, ((h, r, _, __), (y, s, c, mt)) in enumerate(zip(profil, profil[1:])):
            m.fut(
                h * Y,
                y * Y,
                r,
                s,
                c,
                mt,
                8 if r > 0.069 else 16,
                j == 0 or j + 2 == len(profil),
                0.094,
                pi / 8,
            )
    anneau(m, 0.353 * Y, X, Y, 0.039, 0.008, BRONZE, LAITON)
    m.fut(Y * 0.316, Y * 0.389, 0.014, 0.017, FONTE, FER, 10)
    m.boule(-0.341 * Y, (0.033, 0.042, 0.033), BRONZE, LAITON, 14, 7)
    for i in range(8):
        u, _, v = rotation(i * pi / 4)
        w = rotation(i * pi / 4 + pi / 8)[0]
        pts = []
        for h, r in [(-0.144, 0.137), (0.144, 0.165)]:
            for s in (-1, 1):
                pts.append(h * Y + r * u + r * v * 0.41421356 * s)
        m.face([pts[1], pts[0], pts[2], pts[3]], "ffd584", LAMPE, [(1, 1), (0, 1), (0, 0), (1, 0)])
        m.fut(w * 0.148 - Y * 0.151, w * 0.18 + Y * 0.151, 0.012, 0.014, FONTE, FER, 8)
        m.fut(w * 0.153 - Y * 0.119, w * 0.156 - Y * 0.097, 0.016, 0.016, BRONZE, LAITON, 8)
        m.fut(w * 0.173 + Y * 0.1, w * 0.176 + Y * 0.118, 0.017, 0.017, BRONZE, LAITON, 8)
        m.courbe(
            [w * 0.213 + 0.181 * Y, w * 0.177 + 0.194 * Y, w * 0.116 + 0.236 * Y, w * 0.071 + 0.277 * Y],
            [0.011, 0.008, 0.006, 0.008],
            BRONZE,
            LAITON,
            6,
        )
        m.courbe(
            [w * 0.163 - 0.182 * Y, w * 0.093 - 0.216 * Y, w * 0.058 - 0.247 * Y],
            [0.008, 0.006, 0.009],
            FONTE,
            FER,
            6,
        )
        centre = u * 0.158 + 0.017 * Y
        m.boule(centre + u * 0.012, (0.012, 0.013, 0.012), "bc7b31", LAITON, 9, 5)
        for k in (-1, 1):
            q = centre + v * 0.035 * k
            m.courbe(
                [
                    Y * 0.138 + u * 0.17 + v * 0.067 * k,
                    Y * 0.09 + u * 0.165 + v * 0.035 * k,
                    centre + u * 0.01,
                    q - 0.069 * Y,
                    Y * (-0.134) + u * 0.141 + v * 0.056 * k,
                ],
                [0.005, 0.004, 0.005, 0.003, 0.004],
                BRONZE,
                LAITON,
                6,
            )
        m.fut(u * 0.15 - 0.172 * Y, u * 0.164 - 0.172 * Y, 0.009, 0.009, OR, LAITON, 7)
    m.finir(mat)
    serie = Serie(depot, "Fanal", "Chemins", "fanal")
    for x, y, z, d in lumieres:
        serie.poser((x, y, z), X * d, Y * d, Z * d, "ffffff")
