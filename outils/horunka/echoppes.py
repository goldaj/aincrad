"""Objets au pas de la porte, fabriqués et montés à la cote de chaque emplacement."""

from math import cos, sin, tau, pi
import random

from maillage import (
    V,
    X,
    Y,
    Z,
    rotation,
    BOIS,
    BLOC,
    TRONC,
    LAITON,
    PLEIN,
    ARDOISE,
    GRÈS,
    GRAVURE,
    CUIVRE,
    TERRE,
    ÉMAIL,
    FEU,
)
from maisons import OR, FONTE, LIN, NOYER, CHENE, OMBRE, BOIS_BLOND, lampe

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


def ecu(m, p, u, f, couleur, rayon=0.526):
    """Rondache à umbo bombé et clous de cuivre."""
    a = p + Y * 0.012
    m.fut(a - 0.068 * f, a + 0.008 * f, rayon, rayon, NOYER, GRAVURE, 16)
    m.fut(a, a + 0.041 * f, rayon * 1.012, rayon * 0.99, ACIER, ÉMAIL, 16)
    m.fut(a + 0.041 * f, a + 0.069 * f, rayon * 0.847, rayon * 0.806, couleur, GRAVURE, 16)
    m.fut(a + 0.066 * f, a + 0.196 * f, rayon * 0.344, rayon * 0.109, BRONZE, CUIVRE, 12)
    for j in range(12):
        t = tau * j / 12.0
        q = a + 0.046 * f + rayon * 0.924 * (u * cos(t) + Y * sin(t))
        m.boule(q, (0.026, 0.028, 0.027), OR, LAITON, 6, 3)
        if j % 3 == 0:
            s = a + 0.074 * f
            m.face(
                [
                    s + 0.74 * rayon * (cos(t) * u + sin(t) * Y),
                    s + 0.31 * rayon * (cos(t - 0.467) * u + sin(t - 0.467) * Y),
                    s + 0.31 * rayon * (cos(t + 0.467) * u + sin(t + 0.467) * Y),
                ],
                LIN,
                GRAVURE,
            )


def forge(m, b):
    """Halle latérale, feu de forge, enclume et râtelier. Façade locale vers -Z."""
    rng = random.Random(606)
    f = -Z
    c = X * 4.864 + f * b
    # Appentis gris sur consoles, équerres rivetées et ferrures.
    pente = (Z + 0.247 * Y).normalized()
    haut = pente.cross(X)
    axe = (X, haut, pente)
    m.bloc(c + f * 1.651 + Y * 3.176, (4.67, 0.168, 3.664), NOYER, GRAVURE, axe)
    m.bloc(c + f * 1.674 + Y * 3.271, (4.859, 0.089, 3.776), "7d9bac", ARDOISE, axe)
    for i in range(-4, 5):
        a = c + X * i * 0.508
        m.poutre(a + Y * 3.536, a + 3.606 * f + 2.663 * Y, 0.108, CHENE)
    m.bloc(c + f * 3.511 + Y * 2.789, (4.968, 0.244, 0.145), FONTE, GRAVURE)
    for s in (-1, 1):
        p = c + X * 2.112 * s + f * 3.147
        m.bloc(p + 1.345 * Y, (0.204, 2.786, 0.198), NOYER, GRAVURE)
        m.taille_douce(p + 0.327 * Y, (0.399, 0.67, 0.398), "a59889", GRÈS, coupe=0.063)
        for h in (0.612, 2.246, 2.619):
            m.bloc(p + h * Y, (0.264, 0.139, 0.264), FONTE, PLEIN)
            m.boule(p + h * Y + 0.14 * f, (0.028, 0.028, 0.024), BRONZE, CUIVRE)
        m.poutre(p + 1.975 * Y, p - X * 0.664 * s + 2.653 * Y, 0.148, CHENE)
        m.poutre(p + 1.975 * Y, p - f * 0.822 + 2.931 * Y, 0.158, CHENE)
        m.obstacle(p + 1.333 * Y, (0.322, 2.726, 0.322))
        for i in range(4):
            m.bloc(p + X * 0.167 * s + Y * (i * 0.025 + 2.53), (0.291, 0.016, 0.281), ACIER, ÉMAIL)
    four = c + X * 1.018 + f * 0.711
    m.taille_douce(four + Y * 0.401, (1.573, 0.842, 1.291), "978576", BLOC, coupe=0.164)
    m.taille_douce(four + Y * 0.847, (1.652, 0.105, 1.482), "544552", GRÈS, coupe=0.145)
    m.bloc(four + Y * 1.502 - 0.489 * f, (1.495, 1.513, 0.228), "6e5447", BLOC)
    for s in (-1, 1):
        m.bloc(four + X * s * 0.687 + Y * 1.283, (0.247, 1.0, 1.161), "b1785c", BLOC)
        m.bloc(four + X * s * 0.687 + Y * 1.699, (0.308, 0.143, 1.315), "dab18a", GRÈS)
    m.bloc(four + 1.864 * Y, (1.798, 0.279, 1.503), FONTE)
    m.bloc(four + 1.882 * Y, (1.81, 0.064, 1.53), BRONZE, CUIVRE)
    m.fut(four + 1.973 * Y, four + 2.768 * Y, 0.974, 0.451, "695259", CUIVRE, 4, angle=pi / 4)
    m.fut(four + 2.71 * Y, four + 5.721 * Y, 0.453, 0.361, FONTE, GRAVURE, 10)
    for h in (2.736, 3.636, 4.608, 5.384, 5.588):
        r = 0.463 - (h - 3.74) * 0.021
        m.fut(four + Y * h, four + Y * (h + 0.077), r, r + 0.021, BRONZE, CUIVRE, 10)
    m.fut(four + 5.703 * Y, four + 5.735 * Y, 0.312, 0.31, OMBRE, PLEIN)
    m.obstacle(four + 1.018 * Y, (1.657, 2.128, 1.363))
    m.fut(four + 0.899 * Y, four + 0.939 * Y, 0.389, 0.405, "ff770e", FEU)
    for i in range(41):
        p = (
            four
            + X * rng.uniform(-0.46, 0.46)
            + Y * rng.uniform(0.917, 0.991)
            + f * rng.uniform(-0.214, 0.451)
        )
        r = rng.uniform(0.053, 0.133)
        incandescent = rng.random() < 0.54
        m.boule(
            p,
            (r, 0.732 * r, r),
            "ff9327" if incandescent else "402f39",
            FEU if incandescent else GRÈS,
            6,
            3,
        )
    for i in range(2):
        p = four + 1.026 * Y + i * X * 0.193 + f * 0.267
        m.poutre(p - 0.25 * f, p + 0.338 * f, 0.067, "ffd26a", FEU)
        m.poutre(p + 0.348 * f, p + 0.792 * f, 0.058, ACIER, ÉMAIL)
    # Bloc de bois cerclé, bigorne conique et marteau posé en travers.
    a = c + 0.263 * X + f * 2.506
    m.fut(a, a + 0.61 * Y, 0.416, 0.344, "986753", TRONC, 13)
    for h in (0.146, 0.469):
        m.fut(a + h * Y, a + (h + 0.054) * Y, 0.413 - h * 0.088, 0.410 - h * 0.093, FONTE, n=13)
    m.fut(a + 0.606 * Y, a + 0.618 * Y, 0.318, 0.316, BOIS_BLOND, BOIS)
    m.obstacle(a + 0.512 * Y, (0.414, 1.11))
    for h, w, d, k in [
        (0.641, 0.593, 0.426, 0.089),
        (0.739, 0.372, 0.266, 0.167),
        (0.832, 0.491, 0.31, 0.137),
        (0.934, 0.764, 0.352, 0.114),
    ]:
        m.taille_douce(a + h * Y, (w, k, d), "5c6065", ÉMAIL, k=0)
    m.bloc(a + 0.993 * Y, (0.782, 0.029, 0.348), ACIER, ÉMAIL)
    m.fut(a + 0.331 * X + 0.911 * Y, a + 0.806 * X + 0.961 * Y, 0.11, 0.013, ACIER, ÉMAIL, 10)
    m.poutre(a + 1.05 * Y - f * 0.155, a - 0.261 * X + 1.027 * Y + f * 0.36, 0.042, CHENE)
    m.taille_douce(a + 1.073 * Y - 0.069 * f, (0.214, 0.121, 0.109), "5e6b75", ÉMAIL, k=0)
    # Rondaches et pièces brutes de différentes longueurs.
    for i, col in enumerate(("9f452d", "365e76")):
        ecu(m, c + X * (-1.415 + 0.921 * i) + Y * (2.05 + 0.417 * i) + 0.283 * f, X, f, col, 0.503)
    p = c - X * 1.203 + f * 0.646
    m.obstacle(p + 0.674 * Y, (1.595, 1.47, 0.687))
    for s in (-1, 1):
        a = p + 0.734 * s * X
        m.bloc(a + 0.641 * Y, (0.123, 1.355, 0.124), CHENE, BOIS)
        m.bloc(a + 0.059 * Y, (0.141, 0.089, 0.656), NOYER, BOIS)
    for h in (1.01, 0.135):
        m.bloc(p + h * Y, (1.528, 0.116, 0.153), NOYER, BOIS)
    for j in range(-2, 3):
        q = p + X * (0.256 * j) + Y * 0.136 + 0.206 * f
        r = q + Y * rng.uniform(0.887, 1.095) - 0.13 * f
        m.poutre(q, r, 0.079, ACIER, ÉMAIL, 0.024)
        m.poutre(r - X * 0.147, r + X * 0.147, 0.044, OR, LAITON)
        m.poutre(r, r + 0.207 * Y, 0.057, NOYER, BOIS)
        m.boule(r + 0.224 * Y, (0.042, 0.048, 0.042), BRONZE, CUIVRE)
    lampe(m, c + 2.115 * Y + f * 3.157 - 1.773 * X, 0.776)
    m.poutre(c + 2.386 * Y + f * 3.157 - 1.773 * X, c + 2.764 * Y + f * 3.157 - 1.773 * X, 0.032, FONTE)
