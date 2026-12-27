"""Objets au pas de la porte, fabriqués et montés à la cote de chaque emplacement."""

from math import cos, sin, tau
import random

from maillage import (
    V,
    X,
    Y,
    Z,
    rotation,
    PLEIN,
    GRAVURE,
    CUIVRE,
    TERRE,
    ÉMAIL,
)
from maisons import LIN, CHENE, OMBRE, BOIS_BLOND

BRONZE = "b27946"
ACIER = "9cb6bb"
IVOIRE = "fff0c8"
VIF = "ffe499"
FROID = "69868d"
DECOR = "3d7673"


def ceramique(m, p, profil, tons, s=1.0, mat=ÉMAIL, n=12):
    """Profil et filets de couleur d'un pot, d'une cruche ou d'une tasse."""
    for i, ((h, r), (k, u)) in enumerate(zip(profil, profil[1:])):
        ton = tons[i % len(tons)]
        m.fut(p + Y * h * s, p + Y * k * s, r * s, u * s, ton, mat, n, cap=False)
    h, r = profil[-1]
    m.fut(p + (h - 0.013) * s * Y, p + (h - 0.01) * s * Y, r * 0.969 * s, r * 0.982 * s, OMBRE, PLEIN, n)


def pichet(m, p, angle, ton, s=1.0):
    u = rotation(angle)[0]
    ceramique(
        m,
        p,
        [
            (0, 0.073),
            (0.041, 0.094),
            (0.171, 0.121),
            (0.261, 0.065),
            (0.3, 0.069),
            (0.321, 0.083),
            (0.336, 0.087),
        ],
        [BRONZE, ton, ton, IVOIRE, ton, BRONZE],
        s,
    )
    m.courbe(
        [
            p + s * (u * x + Y * y)
            for x, y in ((0.055, 0.292), (0.116, 0.31), (0.163, 0.259), (0.153, 0.179), (0.091, 0.141))
        ],
        0.019 * s,
        ton,
        ÉMAIL,
        7,
    )
    m.fut(
        p + 0.281 * Y * s - u * 0.045 * s,
        p + 0.34 * Y * s - u * 0.103 * s,
        0.048 * s,
        0.029 * s,
        ton,
        ÉMAIL,
        9,
    )


def petit_dejeuner(m, p, angle):
    rng = random.Random(round(p.x * 101))
    u, _, v = rotation(angle)
    for i, (cx, cz) in enumerate([(-0.659, 0.213), (0.618, -0.18)]):
        q = p + u * cx + v * cz
        ceramique(
            m,
            q,
            [(0, 0.047), (0.027, 0.051), (0.126, 0.071), (0.136, 0.072)],
            ["975639", LIN, "538583"],
            n=10,
        )
        anse = u if i else -u
        m.courbe(
            [
                q + x * anse + Y * y
                for x, y in ((0.06, 0.106), (0.099, 0.113), (0.105, 0.081), (0.097, 0.058), (0.051, 0.031))
            ],
            0.012,
            LIN,
            ÉMAIL,
            6,
        )
        assiette = p + (0.343 * u - 0.203 * v) * (1 if i else -1)
        m.boule(assiette + 0.077 * Y, (0.112, 0.063, 0.071), "c76726", TERRE, 10, 5)
        for t in range(-1, 2):
            c = assiette + t * 0.045 * X + Y * (0.131 - abs(t) * 0.005)
            m.poutre(c - Z * 0.028 - X * 0.022, c + Z * 0.027 + X * 0.016, 0.012, "f4c888", TERRE)
        for k in range(3):
            m.boule(
                assiette + X * rng.uniform(-0.13, 0.14) + Z * rng.uniform(-0.115, 0.096) + Y * 0.037,
                (0.013, 0.014, 0.013),
                rng.choice(["db7628", "ffa942", "ffcf84"]),
                TERRE,
                5,
                3,
            )
        couverts = assiette + u * 0.181
        m.fut(
            couverts + v * 0.097 + Y * 0.018,
            couverts - v * 0.051 + Y * 0.022,
            0.009,
            0.006,
            ACIER,
            ÉMAIL,
            5,
        )
        m.boule(couverts - v * 0.076 + Y * 0.022, (0.016, 0.005, 0.033), ACIER, ÉMAIL, 7, 3)
    pichet(m, p - 0.622 * u - 0.110 * v, 2.1, DECOR, 0.867)


def ardoise(m, p, angle, ton, theme):
    """Une ardoise sur chevalet. Petits dessins en relief, pas de texte inventé."""
    u, _, v = rotation(angle)
    a = V(p)
    for s in (-1, 1):
        for k in (-1, 1):
            m.poutre(
                a + 0.393 * k * u + s * 0.304 * v,
                a + 1.231 * Y + 0.393 * k * u + s * 0.024 * v,
                0.079,
                CHENE,
                GRAVURE,
            )
    cote = (Y - v * 0.232).normalized()
    face = u.cross(cote)
    b = a + 0.681 * Y + 0.191 * v
    m.bloc(b, (0.701, 0.906, 0.079), ton, GRAVURE, (u, cote, face))
    for k in (-1, 1):
        m.bloc(b + cote * 0.468 * k, (0.893, 0.087, 0.11), BOIS_BLOND, GRAVURE, (u, cote, face))
        for t in (-1, 1):
            c = b + cote * 0.469 * k + u * 0.368 * t
            m.fut(c + 0.05 * face, c + 0.063 * face, 0.022, 0.021, BRONZE, CUIVRE, 8)

    def trait(x, y, z, w, largeur=0.012):
        m.poutre(
            b + x * u + y * cote + face * 0.053,
            b + z * u + w * cote + face * 0.053,
            largeur,
            "eddeb0",
            PLEIN,
        )

    # Trois entrées pictographiques, une frise, et les traits de craie effacés.
    for h in (0.344, -0.36):
        trait(-0.277, h, 0.277, h)
        for s in (-1, 1):
            trait(0.198 * s, h + 0.026, 0.281 * s, h)
    for j in range(3):
        h = 0.209 - 0.201 * j
        for i in range(4):
            x = -0.086 + 0.043 * i
            trait(x, h, x + 0.014, h + 0.018 * sin(i * 1.71))
            trait(x + 0.014, h + 0.018 * sin(i * 1.71), x + 0.042, h - 0.016 * cos(i * 2.15))
        trait(0.127, h, 0.169, h)
        for i in range(j + 1):
            trait(0.205 + i * 0.027, h - 0.023, 0.215 + i * 0.027, h + 0.026)
        if j == 0 and theme == "cafe":
            trait(-0.291, h + 0.052, -0.15, h + 0.052)
            trait(-0.261, h - 0.037, -0.179, h - 0.037)
            for s in (-1, 1):
                trait(-0.22 + 0.07 * s, h + 0.052, -0.22 + 0.040 * s, h - 0.037)
                trait(-0.22 + 0.02 * s, h + 0.078, -0.22 + 0.027 * s, h + 0.118)
        else:
            c = b + face * 0.055 - u * 0.217 + h * cote
            m.courbe(
                [c + 0.068 * cos(i * tau / 10) * u + 0.046 * sin(i * tau / 10) * cote for i in range(11)],
                0.008,
                LIN,
                PLEIN,
                5,
            )
            trait(-0.263, h - 0.036, -0.205, h + 0.025)
            trait(-0.241, h - 0.046, -0.175, h + 0.028)
    m.obstacle(a + 0.577 * Y, (0.862, 1.173, 0.55), angle)
