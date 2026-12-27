"""Objets au pas de la porte, fabriqués et montés à la cote de chaque emplacement."""

from math import cos, sin, tau, pi

from maillage import (
    V,
    Y,
    rotation,
    PLEIN,
    GRAVURE,
    CUIVRE,
    ÉMAIL,
    LAITON,
)
from maisons import LIN, CHENE, BOIS_BLOND

BRONZE = "b27946"
ACIER = "9cb6bb"
IVOIRE = "fff0c8"
VIF = "ffe499"
FROID = "69868d"
DECOR = "3d7673"


def pichet(m, p, angle, ton, s=1.0):
    """La lèvre et le bec sont un même volume. Le liquide est en retrait."""
    u, _, v = rotation(angle)
    n = 42
    g = "edbc68"
    profil = [
        (0.002, 0.001, IVOIRE),
        (0.068, 0.001, ton),
        (0.076, 0.009, g),
        (0.078, 0.018, ton),
        (0.094, 0.046, ton),
        (0.108, 0.077, ton),
        (0.117, 0.106, IVOIRE),
        (0.1175, 0.109, g),
        (0.119, 0.117, ton),
        (0.119, 0.155, ton),
        (0.116, 0.179, g),
        (0.114, 0.184, IVOIRE),
        (0.112, 0.19, ton),
        (0.104, 0.203, ton),
        (0.082, 0.237, ton),
        (0.066, 0.266, IVOIRE),
        (0.063, 0.276, ton),
        (0.061, 0.299, ton),
        (0.067, 0.321, g),
        (0.071, 0.327, g),
        (0.068, 0.333, IVOIRE),
        (0.062, 0.334, IVOIRE),
        (0.058, 0.327, IVOIRE),
        (0.053, 0.302, IVOIRE),
        (0.054, 0.27, IVOIRE),
        (0.073, 0.229, ton),
        (0.108, 0.165, ton),
        (0.111, 0.118, ton),
        (0.086, 0.048, ton),
        (0.001, 0.028, ton),
    ]

    def pos(i, j):
        a = tau * i / n
        r, h, _ = profil[j]
        pointe = max(0.0, -cos(a)) ** 18
        bec = max(0.0, (h - 0.261) / 0.073)
        return p + s * (
            u * (r * cos(a) - 0.068 * pointe * bec) + v * (r * sin(a)) + Y * (h + 0.023 * bec * pointe)
        )

    def normale(i, j):
        tangent = pos(i + 1, j) - pos(i - 1, j)
        return (pos(i, min(len(profil) - 1, j + 1)) - pos(i, max(0, j - 1))).cross(tangent).normalized()

    for i in range(n):
        for j in range(len(profil) - 1):
            t = profil[j][2]
            points = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]
            m.face(
                [pos(a, b) for a, b in points],
                t,
                LAITON if t == g else ÉMAIL,
                normales=[normale(a, b) for a, b in points],
            )
    m.fut(p + 0.242 * Y * s, p + 0.25 * Y * s, 0.064 * s, 0.064 * s, "693a19", ÉMAIL, n)
    for i in range(24):
        d, _, e = rotation(tau * i / 24)
        q = p + s * (0.12 * d + 0.145 * Y)
        m.face(
            [q - 0.019 * s * Y, q + 0.011 * s * e, q + 0.019 * s * Y, q - 0.011 * s * e],
            g if i % 3 == 0 else IVOIRE,
            ÉMAIL,
        )
        m.boule(q + s * 0.003 * d, (0.0042 * s, 0.0046 * s, 0.0042 * s), ton, ÉMAIL, 8, 4)
    a = p + s * (u * 0.056 + Y * 0.288)
    b = p + s * (u * 0.207 + Y * 0.343)
    c = p + s * (u * 0.171 + Y * 0.163)
    d = p + s * (u * 0.094 + Y * 0.167)

    def anse(t):
        return a * (1 - t) ** 3 + 3.0 * b * t * (1 - t) ** 2 + 3.0 * c * t * t * (1 - t) + d * t**3

    m.courbe(
        [anse(i / 26) for i in range(27)],
        [(0.017 - 0.0054 * sin(pi * i / 26)) * s for i in range(27)],
        ton,
        ÉMAIL,
        12,
    )
    for i in (3, 5, 21):
        m.fut(anse(i / 26), anse((i + 1) / 26), 0.017 * s, 0.0169 * s, g, LAITON, 14)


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
