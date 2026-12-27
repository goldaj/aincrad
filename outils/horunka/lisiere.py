"""Les deux montants couverts, le panneau des chemins et les barrières du plan."""

from math import atan2, cos, sin, tau, pi, ceil
from random import Random

from instances import Serie
from maillage import (
    X,
    Y,
    Z,
    V,
    Lot,
    rotation,
    BOIS,
    PLEIN,
    LAITON,
    BLOC,
    CHAUX,
    GRÈS,
    VITRE,
    TUILE,
    GRAVURE,
    ÉTOFFE,
    FLEUR,
    POMMIER,
    HETRE_VERT,
    BRANCHE,
)
from maisons import FONTE, OR, CHENE, CHEVRON, NOYER, LIN, lampe
from ornements import grappe
from toits import versant, faitage

SAUGE = "367968"
CIEL = "285764"
POMME = "b3432a"
VIEIL_OR = "b27b3e"


def boucle(m, centre, u, v, rayon, ep, ton, mat=LAITON, n=20):
    m.courbe(
        [centre + (u * cos(tau * i / n) + v * sin(tau * i / n)) * rayon for i in range(n + 1)],
        [ep] * (n + 1),
        ton,
        mat,
        7,
        False,
    )


def plinthe(m, p, rng):
    # Taille polygonale. Les assises s'amincissent vers largeur'enduit clair.
    m.fut(p - Y * 0.154, p + 1.062 * Y, 1.435, 1.332, "8c7865", BLOC, 8, angle=pi / 8)
    for i in range(8):
        u, _, v = rotation(i * pi / 4)
        for j in range(4):
            h = 0.032 + j * 0.249
            r = 1.332 - 0.024 * j
            largeur = 2 * r * 0.414
            div = 1 if (i + j) % 3 == 0 else 2
            coupe = rng.uniform(-0.135, 0.153)
            limites = [-largeur / 2, largeur / 2] if div == 1 else [-largeur / 2, coupe, largeur / 2]
            for a, b in zip(limites, limites[1:]):
                c = p + v * ((a + b) / 2) + u * (r + rng.uniform(-0.01, 0.012)) + Y * (h + 0.12)
                m.taille_douce(
                    c,
                    (0.144, 0.241, b - a - 0.009),
                    rng.choice(["d5b39a", "d7bda0", "f0d7b9", "e3c9ae", "bda58e"]),
                    GRÈS,
                    (u, Y, v),
                    2,
                    rng.uniform(0.016, 0.038),
                )
    for a, b, r0, r1, ton in [
        (-0.107, 0.097, 1.607, 1.591, "a78b71"),
        (0.093, 0.173, 1.59, 1.522, "c7a98c"),
        (0.992, 1.059, 1.438, 1.503, "ae876d"),
        (1.047, 1.158, 1.508, 1.493, "dfbe96"),
        (1.157, 1.201, 1.493, 1.387, "ffe0c4"),
    ]:
        m.fut(p + a * Y, p + b * Y, r0, r1, ton, BLOC, 8, angle=pi / 8)


def lucarne(m, o, u, v, j):
    """Chaque baie a son propre arc en bois courbé et son petit réseau de plomb."""
    axes = (u, Y, v)
    for h, t, largeur, ton, d in [
        (1.394, 0.087, 0.657, NOYER, 0.142),
        (1.468, 0.095, 0.732, CHENE, 0.244),
        (1.528, 0.04, 0.68, LIN, 0.198),
    ]:
        m.taille_douce(o + Y * h + u * 0.026, (d, t, largeur), ton, GRAVURE, axes, 2, 0.014)
    for s in (-1, 1):
        m.taille_douce(
            o + u * 0.028 + v * (0.249 * s) + Y * 2.081,
            (0.139, 1.149, 0.104),
            CHEVRON,
            GRAVURE,
            axes,
            1,
            0.015,
        )
        m.taille_douce(
            o + u * 0.063 + v * (0.25 * s) + Y * 2.584,
            (0.154, 0.103, 0.155),
            NOYER,
            GRAVURE,
            axes,
            1,
            0.018,
        )
        m.taille_douce(
            o + u * 0.088 + v * (0.25 * s) + Y * 2.541,
            (0.158, 0.032, 0.136),
            VIEIL_OR,
            LAITON,
            axes,
            1,
            0.006,
        )
    debut = 1.525
    bas = o + Y * debut + u * 0.021
    sommet = bas + 1.066 * Y
    # Surface vitrée derrière la claire-voie.
    m.face(
        [bas + 0.206 * v, bas - 0.206 * v, sommet - 0.206 * v, sommet + 0.206 * v],
        "355e63" if j % 2 == 0 else "446077",
        VITRE,
    )
    for k in range(14):
        a, b = k * pi / 14, (k + 1) * pi / 14
        da, db = v * cos(a) + Y * sin(a), v * cos(b) + Y * sin(b)
        m.face([sommet, sommet + 0.21 * db, sommet + 0.21 * da], "315460", VITRE)
        for r, t, c, mt in [(0.21, 0.098, CHEVRON, GRAVURE), (0.282, 0.022, "e8ae60", LAITON)]:
            pc = sommet + u * (0.067 if mt == GRAVURE else 0.082)
            m.face([pc + r * da, pc + r * db, pc + (r + t) * db, pc + (r + t) * da], c, mt)
            m.face(
                [
                    pc + (r + t) * da,
                    pc + (r + t) * db,
                    pc + (r + t) * db - u * 0.12,
                    pc + (r + t) * da - u * 0.12,
                ],
                c,
                mt,
            )
        m.face(
            [
                sommet + da * 0.21,
                sommet + db * 0.21,
                sommet + db * 0.21 + u * 0.067,
                sommet + da * 0.21 + u * 0.067,
            ],
            NOYER,
            BOIS,
        )
    t = bas + 0.021 * u
    m.taille_douce(t + 0.61 * Y, (0.024, 1.22, 0.029), VIEIL_OR, LAITON, axes, 1, 0.005)
    for j in range(3):
        q = t + Y * (0.189 + j * 0.361)
        for s in (-1, 1):
            m.poutre(q - Y * 0.18, q + v * 0.193 * s, 0.012, "b69c76", LAITON)
            m.poutre(q + v * 0.193 * s, q + Y * 0.18, 0.012, "b69c76", LAITON)
        if j == 1:
            m.boule(q + u * 0.015, (0.053, 0.052, 0.053), OR, LAITON, 10, 6)
    m.taille_douce(sommet + u * 0.044, (0.097, 0.046, 0.494), NOYER, GRAVURE, axes, 2, 0.008)
    for a in (pi / 4, 3 * pi / 4):
        m.poutre(
            sommet + u * 0.042, sommet + u * 0.042 + 0.204 * (v * cos(a) + Y * sin(a)), 0.017, OR, LAITON
        )
    m.boule(sommet + Y * 0.268 + u * 0.087, (0.076, 0.086, 0.076), OR, LAITON, 12, 8)


def girouette(m, o, s):
    m.fut(o - 0.23 * Y, o + 1.714 * Y, 0.053, 0.025, FONTE, PLEIN, 12)
    for h, r, t in [
        (0.032, 0.153, 0.102),
        (0.161, 0.12, 0.099),
        (0.248, 0.082, 0.107),
        (0.427, 0.066, 0.081),
        (1.271, 0.062, 0.047),
        (1.556, 0.07, 0.092),
    ]:
        m.fut(o + h * Y, o + (h + t) * Y, r, 0.78 * r, OR, LAITON, 14)
    m.boule(o + Y * 1.666, (0.071, 0.102, 0.071), OR, LAITON, 16, 8)
    m.fut(o + Y * 1.723, o + Y * 1.921, 0.067, 0.002, OR, LAITON, 9)
    # Deux oriflammes cousues. Départ fixé, bords ourlés et échancrure en queue d'aronde.
    corps = SAUGE if s < 0 else POMME

    def point(a, k):
        longueur = 1.851 - 0.45 * (1.0 - abs(2 * k - 1)) ** 1.5
        d = a * longueur
        return o + V(
            (
                0.024 + d,
                0.635 + 0.611 * k - 0.16 * sin(a * 2.8) + 0.055 * sin(7.0 * d),
                0.187 * sin(4.29 * d) * (0.819 + k * 0.31),
            )
        )

    n = 21
    for i in range(n):
        for j in range(12):
            a, b, u, v = i / n, (i + 1) / n, j / 12, (j + 1) / 12
            teinte = corps
            if j in (0, 11) or i in (0, n - 1):
                teinte = "efbd66"
            if i == 2 or j in (2, 9) and i > 1:
                teinte = LIN
            if abs(abs(i - 7) + abs(j - 5.5) - 3) < 0.8:
                teinte = "ffe1a0"
            m.face(
                [point(a, u), point(b, u), point(b, v), point(a, v)],
                teinte,
                ÉTOFFE,
                [(a, u), (b, u), (b, v), (a, v)],
                [0.197 * a, 0.197 * b, 0.197 * b, 0.197 * a],
            )


def chapeau(m, p, s, lot, crete, rng):
    haut = p + 6.676 * Y
    m.fut(p + Y * 3.956, p + Y * 4.095, 1.937, 2.067, CHEVRON, BOIS, 8, angle=pi / 8)
    for h, r, d, ton, mat in [
        (3.042, 1.468, 0.104, NOYER, BOIS),
        (3.139, 1.517, 0.083, CHENE, BOIS),
        (3.195, 1.546, 0.045, VIEIL_OR, LAITON),
        (3.36, 1.448, 0.092, NOYER, BOIS),
        (3.796, 1.487, 0.116, CHENE, BOIS),
        (3.892, 1.507, 0.056, SAUGE, GRAVURE),
    ]:
        m.fut(p + Y * h, p + Y * (h + d), r, r + 0.018, ton, mat, 8, angle=pi / 8)
    for j in range(8):
        u, _, v = rotation(tau * j / 8)
        d1, d2 = rotation(tau * (j + 0.5) / 8)[0], rotation(tau * (j - 0.5) / 8)[0]
        bord = p + 2.142 * d1 + 4.109 * Y
        autre = p + 2.142 * d2 + 4.109 * Y
        m.face([bord, autre, haut], "fee2c7", TUILE, [(0, 1.4), (0.575, 1.4), (0.287, 0)])
        versant(
            lot,
            None,
            haut,
            (bord + autre) / 2,
            -v,
            0,
            (bord - autre).length * 0.5,
            TUILE,
            "ffcfb4",
            rng,
            0.124,
        )
        faitage(crete, haut, bord, (d1 + Y * 0.74).normalized(), 0.119, "c55638", rng)
        m.poutre(bord, haut, 0.13, "a2402b", GRAVURE)
        m.poutre(autre - Y * 0.073, bord - Y * 0.073, 0.148, NOYER)
        m.poutre(autre - Y * 0.069 + u * 0.073, bord - Y * 0.069 + u * 0.073, 0.056, OR, LAITON, 0.03)
        for k in (-1, 1):
            base = p + v * 0.371 * k
            m.poutre(base + u * 1.11 + Y * 3.338, base + u * 1.879 + Y * 4.031, 0.127, CHEVRON, GRAVURE)
            m.poutre(base + u * 1.205 + Y * 3.748, base + u * 1.849 + Y * 3.996, 0.087, CHENE)
            m.taille_douce(
                base + u * 1.764 + Y * 3.983, (0.534, 0.169, 0.153), CHENE, GRAVURE, (u, Y, v), 0, 0.017
            )
            m.fut(base + u * 2.026 + Y * 3.981, base + u * 2.052 + Y * 3.981, 0.043, 0.037, OR, LAITON, 8)
        # Trèfle de cuivre sous le débord de toiture.
        centre = p + u * 1.324 + Y * 3.618
        m.fut(centre - u * 0.063, centre + u * 0.045, 0.19, 0.175, SAUGE, GRAVURE, 12)
        boucle(m, centre + 0.046 * u, v, Y, 0.151, 0.02, OR, n=14)
        for a in range(3):
            angle = pi * 0.5 + tau * a / 3
            m.boule(
                centre + 0.046 * u + (v * cos(angle) + Y * sin(angle)) * 0.065,
                (0.051, 0.053, 0.054),
                OR,
                LAITON,
                9,
                5,
            )
    girouette(m, haut, s)


def potence(m, p, s):
    u = -s * X
    o = p + u * 1.319 + Y * 2.914
    m.taille_douce(o, (0.105, 0.612, 0.219), FONTE, PLEIN, coupe=0.019)
    for t in (-1, 1):
        m.fut(o + 0.025 * u + 0.241 * Y * t, o + 0.087 * u + 0.241 * Y * t, 0.045, 0.028, OR, LAITON, 10)
    bout = o + 0.881 * u + 0.136 * Y
    m.poutre(o + 0.077 * Y, bout, 0.073, FONTE, PLEIN)
    m.boule(bout, (0.069, 0.072, 0.07), OR, LAITON, 12, 8)
    m.courbe(
        [o - Y * 0.214, o + u * 0.181 - Y * 0.141, o + u * 0.281 - Y * 0.039, o + u * 0.421 + Y * 0.099],
        [0.054, 0.043, 0.035, 0.032],
        FONTE,
        PLEIN,
        9,
    )
    boucle(m, o + u * 0.157 - Y * 0.009, u, Y, 0.112, 0.027, FONTE, PLEIN, 16)
    boucle(m, o + u * 0.557 + Y * 0.043, u, Y, 0.078, 0.018, VIEIL_OR, n=17)
    m.fut(bout - 0.113 * u, bout - 0.113 * u - 0.173 * Y, 0.027, 0.02, FONTE, PLEIN, 10)
    lampe(m, bout - 0.113 * u - 0.697 * Y, 1.462)
    for i in range(3):
        q = bout - 0.113 * u + Y * (-1.195 - i * 0.057)
        m.boule(q, (0.053 - 0.009 * i, 0.061, 0.053 - 0.009 * i), OR, LAITON, 10, 7)


def grimpante(m, p, a, rng, amplitude):
    d = 1 if a < pi else -1

    def rameau(t):
        theta = a + d * (0.274 * sin(t * 8.6) + t * 0.667)
        rad = rotation(theta)[0]
        return p + Y * (3.174 * t - 0.03) + rad * (1.566 - 0.182 * t + 0.065 * sin(t * 12.7))

    n = 21
    m.courbe(
        [rameau(k / n) for k in range(n + 1)],
        [0.081 - 0.053 * k / n for k in range(n + 1)],
        "65432d",
        BOIS,
        9,
    )
    for k in range(8):
        t = 0.092 + k * 0.128
        c = rameau(t)
        u = V((c.x - p.x, 0, c.z - p.z)).normalized()
        v = u.cross(Y)
        grappe(m, c + u * 0.063, v, u, rng, rng.uniform(0.52, 0.951), k > 5)
    pts = []
    for j in range(16):
        u, _, v = rotation(a + (j / 15 - 0.34) * amplitude * d)
        c = p + u * (1.539 + 0.048 * sin(j)) + Y * (3.217 + 0.087 * sin(0.7 * j))
        pts.append(c)
        if j % 2 == 0:
            grappe(m, c, v, u, rng, rng.uniform(0.668, 1.164), j % 6 != 2)
    m.courbe(pts, [0.037] * 16, NOYER, BOIS, 7)


def massif(m, p, u, rng, r=1.0):
    for i in range(10):
        delta = rng.uniform(-1.0, 1.0)
        q = p + u * delta * r + (u.cross(Y)) * rng.uniform(-0.292, 0.287) - Y * 0.043
        a, _, b = rotation(rng.uniform(-pi, pi))
        teinte = rng.choice(["abcb7b", "e9ffad", "e4eb98", "b6e297", "9ec993"])
        for j in range(4):
            t = a * cos(j * 2.4) + b * sin(j * 2.4)
            taille = rng.uniform(0.343, 0.741) * r
            v = Y.cross(t).normalized()
            direction = t * taille * 0.62 + Y * taille
            m.panneau(
                q + direction * 0.46,
                v * 1.18 * taille,
                direction,
                teinte,
                rng.choice([HETRE_VERT, POMMIER, BRANCHE]),
                0.033,
                True,
            )
        if i % 2 == 0:
            for j in range(2):
                v, t = (a, b) if j == 0 else (b, a)
                d = Y * rng.uniform(0.487, 0.943) * r + v * 0.211
                m.panneau(
                    q + d * 0.514,
                    t * r * 0.807,
                    d,
                    rng.choice([LIN, "ffad9c", "edeeff", "ffe3bf"]),
                    FLEUR,
                    0.064,
                    True,
                )


def cloture(m, a, b, rng, importante=False, doublon=False):
    """Les extrémités, les obstacles et taille'orientation suivent les polylignes du plan."""
    d = b - a
    ax = V((d.x, 0, d.z)).normalized()
    v = ax.cross(Y)
    n = ceil(d.length / 3.15)
    for i in range(n + 1):
        q = a + d * (i / n)
        if i > 0 or not doublon:
            pivot = rng.uniform(-0.104, 0.102)
            x1 = ax * cos(pivot) + v * sin(pivot)
            z1 = x1.cross(Y)
            axes = (x1, Y, z1)
            h = rng.uniform(1.34, 1.484) + (0.185 if importante else 0.0)
            taille = 0.286 if importante else 0.221
            m.taille_douce(
                q + Y * (h / 2 - 0.117),
                (taille, h + 0.234, taille),
                rng.choice([CHEVRON, "986244", "7c553f", "926246"]),
                BOIS,
                axes,
            )
            m.taille_douce(q + Y * 0.141, (taille + 0.049, 0.354, taille + 0.049), NOYER, GRAVURE, axes)
            for e in [0, h - 0.346]:
                m.taille_douce(
                    q + Y * (0.294 + e),
                    (taille + 0.062, 0.065, taille + 0.062),
                    FONTE if importante else "694132",
                    PLEIN if importante else BOIS,
                    axes,
                    coupe=0.018,
                )
            m.taille_douce(
                q + Y * (h + 0.013), (taille + 0.099, 0.068, taille + 0.099), CHENE, GRAVURE, axes
            )
            m.fut(
                q + Y * (h + 0.04),
                q + Y * (h + 0.165),
                taille * 0.928,
                0.069,
                SAUGE if importante else NOYER,
                GRAVURE,
                4,
                angle=atan2(x1.z, x1.x) + pi / 4,
            )
            if importante:
                m.boule(q + Y * (h + 0.171), (0.058, 0.071, 0.058), OR, LAITON, 10, 7)
            if i % 3 == 1:
                massif(m, q, ax, rng, 0.773 if not importante else 1.077)
        if i < n:
            suivant = a + d * ((i + 1) / n)
            for k, hauteur in enumerate((0.478, 1.061)):
                c = q + Y * (hauteur + rng.uniform(-0.045, 0.055)) + v * 0.13
                e = suivant + Y * (hauteur + rng.uniform(-0.046, 0.058)) + v * 0.129
                ep = (0.157 + 0.036 * k) * (0.981 if importante else 0.781)
                ton = rng.choice([CHENE, CHEVRON, "a46941", "af774c", "b58058"])
                m.poutre(c - ax * 0.057, e + ax * 0.056, ep, ton, BOIS, 0.102)
                for bout in (c, e):
                    m.fut(bout + v * 0.046, bout + 0.081 * v, 0.037, 0.029, FONTE, PLEIN, 9)
                if k == 1 and (rng.random() < 0.31 or importante):
                    grappe(
                        m,
                        c.lerp(e, rng.uniform(0.19, 0.869)) + Y * 0.112,
                        v.cross(Y),
                        v,
                        rng,
                        rng.uniform(0.492, 1.018),
                        i == 1,
                    )
            if importante or i % 5 == 1:
                u, t = (q, suivant) if i % 2 == 0 else (suivant, q)
                m.poutre(u + Y * 0.474 + v * 0.041, t + Y * 1.064 + v * 0.041, 0.109, NOYER, BOIS, 0.077)
    m.obstacle((a + b) * 0.5 + Y * 0.617 + v * 0.058, (d.length + 0.178, 1.357, 0.312), atan2(d.z, d.x))


def chemins(m, p, rng):
    # Le panneau emploie trois pictogrammes. Le verger et le village sont au nord-est et au sud-est.
    m.obstacle(p + Y * 1.184, (0.286, 2.553))
    m.taille_douce(p + Y * 1.213, (0.194, 2.693, 0.191), CHENE, BOIS)
    m.fut(p + Y * 2.54, p + Y * 2.619, 0.179, 0.168, SAUGE, GRAVURE, 8)
    m.fut(p + Y * 2.618, p + Y * 2.824, 0.209, 0.017, NOYER, GRAVURE, 8)
    m.boule(p + 2.831 * Y, (0.062, 0.081, 0.062), OR, LAITON, 10, 5)
    for h in (0.24, 1.187, 2.43):
        m.taille_douce(p + Y * h, (0.236, 0.079, 0.231), FONTE, PLEIN)
    for j, (a, h, teinte) in enumerate(
        [(-pi * 0.5, 2.217, SAUGE), (-0.401, 1.832, POMME), (1.146, 1.458, CIEL)]
    ):
        u, _, v = rotation(a)
        o = p + Y * h + v * 0.153
        m.taille_douce(o + u * 0.326, (1.129, 0.319, 0.082), CHEVRON, GRAVURE, (u, Y, v), 0, 0.017)
        for s in (-1, 1):
            t = s * v
            base = o + t * 0.044
            m.taille_douce(base + u * 0.364, (1.033, 0.268, 0.024), teinte, GRAVURE, (u, Y, v), 0, 0.01)
            for k in (-1, 1):
                m.fut(
                    base + 0.009 * t + Y * k * 0.091,
                    base + 0.029 * t + Y * k * 0.091,
                    0.025,
                    0.02,
                    OR,
                    LAITON,
                    8,
                )
                m.poutre(
                    base + u * 0.114 + t * 0.016 + Y * 0.112 * k,
                    base + u * 0.859 + t * 0.016 + Y * 0.112 * k,
                    0.007,
                    LIN,
                    LAITON,
                )
            m.face(
                [
                    base + u * 0.88 - Y * 0.232 + t * 0.013,
                    base + u * 1.144 + t * 0.013,
                    base + u * 0.88 + Y * 0.232 + t * 0.013,
                ],
                teinte,
                GRAVURE,
            )
            m.face(
                [
                    base + u * 0.881 - Y * 0.124 + t * 0.019,
                    base + u * 1.061 + t * 0.019,
                    base + u * 0.881 + Y * 0.124 + t * 0.019,
                ],
                LIN,
            )
            c = base + u * 0.344 + t * 0.023
            if j == 1:
                for k in [-1, 1]:
                    m.fut(c + 0.026 * u * k, c + 0.007 * t + 0.026 * u * k, 0.064, 0.061, LIN, PLEIN, 13)
                m.poutre(c + 0.029 * Y, c + Y * 0.106 + u * 0.034, 0.016, LIN)
                m.boule(c + 0.079 * Y - u * 0.028, (0.029, 0.013, 0.024), LIN)
            elif j == 2:
                m.face([c - 0.102 * u, c + 0.089 * Y, c + 0.102 * u], LIN)
                m.taille_douce(c - Y * 0.036, (0.144, 0.082, 0.024), LIN, PLEIN, (u, Y, v), 0)
                m.bloc(c + t * 0.019 - Y * 0.047, (0.041, 0.056, 0.011), CIEL, PLEIN, (u, Y, v))
            else:
                for r in [-0.06, 0.051]:
                    d = c + u * r
                    m.face([d - 0.079 * u - 0.03 * Y, d + 0.089 * Y, d + 0.079 * u - 0.03 * Y], LIN)
                    m.poutre(d + 0.012 * Y, d - 0.073 * Y, 0.021, LIN)
            for k in range(3):
                m.poutre(c + u * (0.246 + 0.097 * k) + 0.042 * Y, c + u * (0.295 + 0.097 * k), 0.015, LIN)
                m.poutre(c + u * (0.246 + 0.097 * k) - 0.042 * Y, c + u * (0.295 + 0.097 * k), 0.015, LIN)
        m.face(
            [
                o + u * 0.879 - Y * 0.232 - v * 0.057,
                o + u * 1.144 - v * 0.057,
                o + u * 1.144 + v * 0.057,
                o + u * 0.879 - Y * 0.232 + v * 0.057,
            ],
            CHENE,
            BOIS,
        )
        m.face(
            [
                o + u * 0.879 + Y * 0.232 - v * 0.057,
                o + u * 1.144 - v * 0.057,
                o + u * 1.144 + v * 0.057,
                o + u * 0.879 + Y * 0.232 + v * 0.057,
            ],
            CHENE,
            BOIS,
        )
    massif(m, p, X, rng, 0.583)


def campagne(profil, mat, altitude, depot):
    gx, gz, delta = profil["porte"]
    centre = (gx, altitude(gx, gz), gz)
    m = Lot("Porte_du_bois", centre, groupe="Paysage")
    lot = Serie(depot, "Losange", "Bois", "toit", centre)
    crete = Serie(depot, "Faitiere", "Bois", "crete", centre)
    rng = Random(89231)
    for s in (-1, 1):
        p = s * delta * X
        m.obstacle(p + 2.037 * Y, (1.487, 4.13))
        plinthe(m, p, rng)
        m.fut(p + 1.151 * Y, p + 4.01 * Y, 1.367, 1.333, "ffdcae", CHAUX, 8, angle=pi / 8)
        for j in range(8):
            u, _, v = rotation(j * pi / 4)
            coin, _, t = rotation(j * pi / 4 + pi / 8)
            m.taille_douce(
                p + coin * 1.323 + 2.57 * Y,
                (0.187, 2.756, 0.178),
                NOYER,
                GRAVURE,
                (coin, Y, t),
                coupe=0.016,
            )
            for h in (1.294, 2.94):
                m.taille_douce(
                    p + coin * 1.352 + h * Y, (0.208, 0.098, 0.212), CHENE, GRAVURE, (coin, Y, t)
                )
            o = p + 1.257 * u
            if (s == 1 and j == 4) or (s == -1 and j == 0):
                for k in (-1, 1):
                    m.poutre(
                        o + 0.031 * u + 0.42 * k * v + Y * 1.242,
                        o + 0.029 * u - 0.42 * k * v + Y * 2.943,
                        0.094,
                        CHENE,
                        GRAVURE,
                    )
            else:
                lucarne(m, o, u, v, j)
        potence(m, p, s)
        chapeau(m, p, s, lot, crete, rng)
        grimpante(m, p, 1.97 if s == -1 else 0.466, rng, 2.364 if s == -1 else 1.205)
        grimpante(m, p, 4.26 if s == -1 else 5.59, rng, 1.225)
        cloture(m, p + s * X * 1.208 + Z * 0.333, p + X * s * (17 - delta) + Z * 4, rng, True, True)
        massif(m, p + 1.428 * Z + 0.458 * X * s, X, rng, 1.083 if s == -1 else 0.798)
        massif(m, p - 1.511 * Z - 0.36 * X * s, X, rng, 0.781)
    chemins(m, X * 3.745 + Z * 3.632, rng)
    m.finir(mat)
    m = Lot("Enclos", groupe="Paysage")
    for ligne in profil["barrieres"]:
        for i, ((x, z), (u, v)) in enumerate(zip(ligne, ligne[1:])):
            cloture(m, V((x, altitude(x, z), z)), V((u, altitude(u, v), v)), rng, doublon=i > 0)
    m.finir(mat)
