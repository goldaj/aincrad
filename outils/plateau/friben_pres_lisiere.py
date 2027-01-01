"""Le chantier des hêtres et la fenêtre du grand lac."""

from math import tau, pi, sin, cos
from random import Random

from fabrique_blender import (
    X,
    Y,
    Z,
    point as p,
    radial as d,
    equerre,
    melange,
    cintre,
    anneau,
    disque,
    feuille,
    GRÈS,
    BOIS,
    LAITON,
    FER,
    ÉMAIL,
    LAMPE,
    TRONC,
    ROC,
)
from lexio_ville_atelier import solide
from friben_pres_parcelles import mousse, BRUN, BOIS_USE, FER_NOIR
from friben_pres_bois import ARBRES


def billes(o, c, q, u):
    v = u.cross(Y)
    for t in (-1, 1):
        solide(o, c, q + u * t * 1.531 + Y * 0.037, (0.241, 0.279, 2.38), BRUN, BOIS, u)
        for s in (-1, 1):
            o.fut(
                q + u * t * 1.53 + v * s * 1.03 - Y * 0.135,
                q + u * t * 1.53 + v * s * 1.07 + Y * 1.17,
                0.071,
                0.053,
                BOIS_USE,
                TRONC,
                7,
            )
    for i in range(3):
        for j in range(5 - i):
            a = q + v * ((j - 2 + i * 0.5) * 0.406) + Y * (0.37 + i * 0.361)
            demi = 1.936 + 0.141 * sin(i + j * 3.21)
            o.fut(
                a - u * demi,
                a + u * demi,
                0.204,
                0.194,
                melange(BRUN, 1.0 + 0.242 * cos(j * 0.99 + i)),
                TRONC,
                9,
            )
            for s in (-1, 1):
                m = a + u * (s * demi)
                disque(o, m + u * s * 0.005, u, 0.166, 0.019, "ddb778", BOIS, 11)
                for k in (0.043, 0.11):
                    anneau(o, m + u * s * 0.018, v, Y, k, 0.004, "ab7644", BOIS, 11)
    c.bloc(q + Y * 0.673, (3.89, 1.12, 1.814), BOIS_USE, BOIS, equerre(u))


def bois(g, o, c, espace):
    r = Random(8820)
    for x, z, a in [(-6.48, -2.13, 0.107), (-0.3, 6.37, -0.55), (13.0, -11.0, -0.68)]:
        billes(o, c, p(*espace.pied(x, z)), d(a))
        espace.reserver(x, z, 2.94)
    # Quatre tiges isolées portent le couvert autour de la coupe.
    for i, (x, z) in enumerate(
        [(7.0, 0.94), (-4.0, -5.0), (2.0, -6.0), (-6.0, 11.0), (18.0, -3.0), (-16.0, -9.0)]
    ):
        q = p(*espace.pied(x, z))
        g.pose(ARBRES, f"OrmeDesCroisees{i % 4}", q, i * 2.39, 1.147)
        espace.reserver(x, z, 3.83)
    for i, (x, z) in enumerate(
        [(-2.0, -3.0), (3.21, 0.7), (-5.0, -7.0), (8.0, 3.0), (7.0, -11.0), (-14.0, 3.0)]
    ):
        a = p(*espace.pied(x, z))
        espace.reserver(x, z, 1.17)
        rayon = r.uniform(0.343, 0.522)
        h = r.uniform(0.297, 0.579)
        o.fut(a - Y * 0.17, a + Y * h, rayon + 0.154, rayon, BRUN, TRONC, 12)
        c.fut(a - Y * 0.18, a + Y * h, rayon + 0.141, rayon, BRUN, TRONC, 9)
        disque(o, a + Y * h, Y, rayon * 0.829, 0.023, "c99f65", BOIS, 14)
        for j in range(6):
            u = d(j * 2.39)
            anneau(
                o,
                a + Y * (h + 0.016) + X * 0.024,
                Y.cross(u),
                u,
                rayon * (0.713 - j * 0.096),
                0.006,
                "ad7442",
                BOIS,
                18,
            )
            o.fut(
                a + u * (rayon + 0.255) - Y * 0.04,
                a + u * (rayon - 0.057) + Y * h * 0.69,
                0.113,
                0.053,
                BRUN,
                TRONC,
                6,
            )
            if j < i:
                b = a + u * (rayon + 0.368)
                o.fut(b, b + Y * 0.189, 0.044, 0.022, "dbc998", BOIS, 6)
                o.boule(b + Y * 0.188, (0.117, 0.076, 0.124), "b46438", ROC, 8, 4)
        if i == 0:
            b = a + Y * h
            o.poutre(b + Y * 0.051, b + X * 0.54 + Y * 0.433, 0.062, BOIS_USE)
            o.bloc(b + Y * 0.079, (0.211, 0.171, 0.089), FER_NOIR, FER, equerre(d(-0.097)))
        mousse(o, a + Z * (rayon + 0.338), X, 18, 744 + i)


def eperon(o, c, q, u, v, h, r, seed):
    """Joint de banc, cristaux de quartz et fougères au pied des aiguilles."""
    rng = Random(seed)
    teinte = rng.choice(("938675", "bc9868", "a99278", "a0886d"))
    decalage = u * rng.uniform(-0.381, 0.443) + v * rng.uniform(-0.257, 0.254)
    c.fut(q - Y * 0.462, q + Y * (h - 0.29) + decalage, r * 0.973, r * 0.513, teinte, ROC, 7)
    for i in range(5):
        a, b = i * 0.2, (i + 1) * 0.2
        e = q + decalage * a + Y * (h * a - (0.537 if i == 0 else 0.109))
        f = q + decalage * b + Y * (h * b)
        demi = r * (1.0 - a * 0.46)
        o.fut(
            e,
            f,
            demi * rng.uniform(0.91, 1.133),
            demi * 0.903,
            melange(teinte, rng.uniform(0.843, 1.13)),
            ROC,
            6,
            angle=seed * 0.663,
        )
        if i == 2:
            disque(o, e + Y * 0.168, Y, demi * 1.03, 0.095, "d6bc84", ROC, 6)
    for j in range(5):
        a = d(j * 2.3999 + seed)
        b = q + a * (r + 0.096) - Y * 0.18
        m = b + a * rng.uniform(0.22, 0.63) + Y * rng.uniform(0.45, 1.96)
        o.fut(b, m, 0.226, 0.139, "8ac4af", ÉMAIL, 5)
        o.fut(m, m + (m - b) * 0.21, 0.14, 0.006, "c7fad4", ÉMAIL, 5)
        feuille(o, b + Y * 0.083, a * 0.683 + Y * 0.733, a.cross(Y) * 0.173, "829952")


def lisiere(g, o, c, espace):
    u = p(1.0, 0.0, -0.4).normalized()
    v = u.cross(Y)
    # La route reste visible dans demi'ouverture quand on regarde vers demi'ouest.
    for k, (x, z, h) in enumerate(((10.0, -4.0, 4.379), (20.0, -8.0, 6.924))):
        q = p(*espace.pied(x, z))
        for t in (-1, 1):
            b = q + v * (t * 3.734)
            espace.cases.reserver(b.x, b.z, 3.176)
            eperon(o, c, b, v, u, h + 0.317, 1.589, 116 + k * 2 + t)
        m = q + Y * h
        cintre(o, m, v, -u, 2.57, 2.39, 1.416, 1.886, "b09a80", ROC, 13, claveaux=True, cle=0.306)
        cintre(c, m, v, -u, 2.617, 2.43, 1.228, 1.79, "a99783", ROC, 11)
        for t in (-1, 1):
            anneau(o, m + t * u * 0.951, v, Y, 2.815, 0.068, "ddb26a", LAITON, 25, 0.0, pi, 2.643)
            for j in range(7):
                a = (j + 0.5) * pi / 7
                disque(
                    o,
                    m + v * (3.28 * cos(a)) + Y * (3.123 * sin(a)) + u * t * 0.973,
                    u,
                    0.117,
                    0.148,
                    "f3dd99",
                    LAMPE,
                    7,
                )
        g.eclairer(m - Y * 0.852, "a6eee2", 6.12, 0.558)
    for i, (x, z, h, demi) in enumerate(
        [
            (14.0, 4.0, 8.0, 1.716),
            (18.0, 7.0, 6.0, 1.61),
            (19.0, 2.0, 14.0, 2.14),
            (24.0, 1.0, 5.0, 2.094),
            (25.0, -5.0, 6.0, 1.57),
            (8.0, -13.0, 7.0, 1.214),
            (10.0, -15.0, 11.0, 1.78),
            (16.0, -16.0, 9.0, 1.654),
            (-12.0, 10.0, 12.0, 2.69),
            (-14.0, 15.0, 7.0, 2.087),
            (-14.0, 5.0, 18.0, 2.739),
            (-18.0, 13.0, 8.0, 1.77),
        ]
    ):
        q = p(*espace.pied(x, z))
        eperon(o, c, q, v, u, h, demi, 186 + i)
        espace.reserver(x, z, demi + 1.79)
    # Le viseur sur pied répond au dessin de la porte, sans balise de jeu.
    m = p(*espace.pied(40.0, -16.0))
    espace.reserver(40.0, -16.0, 2.2)
    disque(c, m + Y * 0.351, Y, 0.68, 1.244, "bfa576", GRÈS, 10)
    for h, demi, e, teinte in (
        (0.021, 0.975, 0.261, "8c6f4a"),
        (0.296, 0.697, 0.378, "ecd29a"),
        (0.678, 0.51, 0.423, "5c9781"),
        (0.946, 0.624, 0.134, "cd9d4b"),
    ):
        disque(o, m + Y * h, Y, demi, e, teinte, GRÈS, 10)
    q = m + Y * 2.069
    for a, demi in ((0.0, 1.17), (0.643, 1.052), (1.314, 0.934)):
        b = d(a + 1.19)
        anneau(o, q, b, Y, demi, 0.052, "d7ad5a", LAITON, 33)
        for i in range(12):
            z = tau * i / 12
            o.boule(q + (b * cos(z) + Y * sin(z)) * demi, (0.097, 0.099, 0.098), "7fa68d", ÉMAIL, 6, 3)
    o.boule(q, (0.197, 0.192, 0.192), "f2d189", LAMPE, 10, 6)
    g.eclairer(q, "ffe5ad", 4.0, 0.243)
