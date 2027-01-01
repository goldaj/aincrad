"""Les restes à ciel ouvert et la fauche du champ du sud."""

from math import tau, sin, cos
from random import Random

from fabrique_blender import (
    X,
    Y,
    Z,
    point as p,
    radial as d,
    equerre,
    melange,
    anneau,
    disque,
    feuille,
    corolle,
    GRÈS,
    BOIS,
    LAITON,
    FER,
    BLOC,
    TRONC,
    ROC,
    CHAUME,
)
from lexio_ville_atelier import solide
from friben_pres_plan import RUINES

BRUN = "73513b"
BOIS_USE = "957c59"
FER_NOIR = "4d4846"
DORURE = "bd9148"
LICHEN = "a3a153"


def arase(o, c, q, u, w, k):
    """L'arase est marchable sur le terrain plan des deux types de vestiges."""
    r = Random(464 + k)
    v = u.cross(Y)
    h = 0.048 + 0.004 * k
    if w >= 3.0 or h >= 0.1:
        raise ValueError("Arase hors gabarit")
    c.bloc(q - Y * 0.092, (w, 0.184 + 2 * h, w), "c7b698", BLOC, equerre(u))
    o.bloc(q - Y * 0.115, (w - 0.171, 0.245, w - 0.171), "807559", BLOC, equerre(u))
    for j in range(4):
        for i in range(6):
            pos = q + u * (w * 0.5 - 0.108) + v * ((w - 0.216) * ((i + 0.5) / 6 - 0.5) + 0.108)
            couleur = melange(("b1a488", "968b72", "aca58f", "b1a282")[j], r.uniform(0.918, 1.116))
            y = h - r.uniform(0.001, 0.0186)
            o.bloc(
                pos + Y * (y - 0.112), (0.216, 0.224, (w - 0.216) / 6 - 0.009), couleur, GRÈS, equerre(u)
            )
            if r.random() < 0.54:
                for t in range(3):
                    a = pos + u * r.uniform(-0.064, 0.051) + v * r.uniform(-0.128, 0.112)
                    o.boule(
                        a + Y * y,
                        (0.034, 0.009 + r.random() * 0.006, 0.044),
                        melange(LICHEN, r.uniform(0.81, 1.18)),
                        ROC,
                        6,
                        3,
                    )
        u, v = v, -u
    if k:
        for i in range(5):
            a = q + u * r.uniform(-0.72, 0.72) + v * r.uniform(-0.78, 0.78)
            disque(o, a + Y * 0.018, Y, r.uniform(0.11, 0.23), r.uniform(0.007, 0.017), "8f9357", ROC, 9)


def mousse(o, q, u, n, graine, hauteur=1.0, etendue=0.646):
    r = Random(graine)
    for i in range(n):
        v = d(i * 2.39 + graine)
        a = q + u * r.uniform(-etendue, etendue) + u.cross(Y) * r.uniform(-0.121, 0.121) - Y * 0.04
        feuille(
            o,
            a,
            v * r.uniform(0.047, 0.256) + Y * r.uniform(0.093, 0.447) * hauteur,
            v.cross(Y) * r.uniform(0.019, 0.065),
            r.choice(("92a043", "7d9136", "729342", "92ae64")),
        )


def masure(g, o, c, espace):
    # La voie passe sur le plancher. La rive de la porte reste hors chaussée.
    q = p(*espace.pied(0.0, 0.54))
    espace.reserver(0.0, 0.54, 2.4)
    arase(o, c, q, X, 2.86, 0)
    for i in range(12):
        b = q + X * ((i - 5.5) * 0.202) + Y * (0.034 + 0.005 * cos(i * 2.1))
        o.bloc(b, (0.196, 0.054, 2.426), ("8e7454", "aa895e", "766346", "998363")[i % 4], BOIS)
        for t in (-1, 1):
            disque(o, b + Z * (1.119 * t) + Y * 0.027, Y, 0.016, 0.009, FER_NOIR, FER, 6)
    r = Random(6140)
    for i, (a, h) in enumerate(((-1.28, 0.813), (-0.443, 2.122), (0.764, 1.491))):
        b = q + X * a + Z * 1.271
        axe = b + Y * h + X * (0.037 * cos(i * 2.63))
        o.poutre(b - Y * 0.137, axe, 0.171, melange(BRUN, 1.0 + 0.139 * i), TRONC)
        c.poutre(b - Y * 0.137, axe, 0.171, BRUN)
        for j in range(9):
            u = d(j * tau / 9)
            x = axe + u * 0.058 - Y * 0.077
            o.fut(x, x + Y * r.uniform(0.082, 0.295) + u * 0.018, 0.028, 0.002, BOIS_USE, BOIS, 4)
        for j in range(2):
            o.bloc(b + Y * (0.152 + j * 0.087), (0.201, 0.043, 0.201), FER_NOIR, FER)
        mousse(o, b + Z * 0.224, X, 15, 912 + i, 0.72)
    hinge = q - X * 0.441 + Z * 1.386 + Y * 0.127
    u = d(0.412)
    v = u.cross(Y)
    # Battant retenu par deux pentures, échardes du montant libre.
    for j in range(6):
        w = 0.16
        hauteur = 1.784 - 0.012 * j + r.uniform(-0.041, 0.033)
        a = hinge + u * (0.128 + w * (j + 0.5))
        o.bloc(
            a + Y * (hauteur * 0.5),
            (w - 0.004, hauteur, 0.072),
            ("816342", "9e865d", "997355", "6a513c", "8a6c4a", "816043")[j],
            BOIS,
            equerre(u),
        )
        for t in (-1, 1):
            h = r.uniform(0.185, 0.538)
            o.poutre(
                a + v * (0.038 * t) + Y * h,
                a + v * (0.038 * t) + Y * (h + r.uniform(0.1, 0.47)) + u * 0.012,
                0.007,
                BRUN,
            )
    c.bloc(hinge + u * 0.608 + Y * 0.892, (0.961, 1.787, 0.094), BRUN, BOIS, equerre(u))
    for y in (0.238, 1.147):
        b = hinge + Y * y
        disque(o, b, Y, 0.062, 0.197, FER_NOIR, FER, 9)
        for t in (-1, 1):
            o.bloc(b + u * 0.437 + v * (t * 0.053), (0.851, 0.076, 0.031), FER_NOIR, FER, equerre(u))
            for j in range(4):
                disque(o, b + u * (j * 0.183 + 0.178) + v * (t * 0.071), v, 0.021, 0.022, DORURE, LAITON, 6)
    b = hinge + u * 0.883 + Y * 0.802
    for t in (-1, 1):
        disque(o, b + v * (0.057 * t), v, 0.087, 0.047, DORURE, LAITON, 9)
        anneau(o, b - Y * 0.074 + v * (0.117 * t), u, Y, 0.088, 0.015, DORURE, LAITON, 15)
        disque(o, b + v * (0.091 * t), v, 0.034, 0.079, "f9df84", LAITON, 8)
    # Éclat minuscule au soleil. Le bois reste à ciel ouvert.
    g.eclairer(b + v * 0.232, "ffd982", 0.88, 0.113)
    for x, z in [(-1.548, 1.99), (1.72, 1.96)]:
        a = q + X * x + Z * z
        mousse(o, a, X, 21, int(abs(x) * 745), 0.78)
        for j in range(6):
            t = a + Z * (j * 0.146 - 0.217) + X * 0.022 * j
            if t.z < q.z + 1.11:
                continue
            u = d(j * 2.37)
            o.fut(t, t + Y * 0.339 + u * 0.051, 0.015, 0.006, LICHEN, TRONC, 4)
            corolle(o, t + Y * 0.337 + u * 0.051, u + Y * 0.682, u.cross(Y), 0.056, "efbe65", nb=5)


def ouest(g, o, c, espace):
    for k, (a, b, angle, w) in enumerate(RUINES, 1):
        q = p(*espace.pied(a, b))

        u = d(angle)
        v = u.cross(Y)
        arase(o, c, q, u, w, k)
        # Alterner les coins pour laisser le milieu et les deux diagonales lisibles.
        coin = next(
            m
            for i in [-1, 1]
            for j in [-1, 1]
            if espace.cases.libre((m := q + (u * i + v * j) * (w * 0.5 - 0.098)).x, m.z, 0.12)
        )
        h = 0.284 + 0.142 * cos(2.395 * k)
        axe = coin + Y * h + u * 0.023
        o.fut(coin - Y * 0.031, axe, 0.047, 0.038, BRUN, TRONC, 6)
        o.fut(axe, axe + Y * 0.042, 0.035, 0.012, BOIS_USE, BOIS, 6)
        for j in range(32):
            m = (u, v, -u, -v)[j % 4]
            base = q + m * (w * 0.5 + 0.097) + m.cross(Y) * ((j // 4 - 3.5) * 0.323)
            if espace.cases.libre(base.x, base.z, 0.061):
                mousse(o, base, m.cross(Y), 7, j + 65 * k, 0.77, etendue=0.209)
        mousse(o, coin, u, 15, 212 * k, 1.07, etendue=0.23)
        espace.reserver(a, b, w * 0.83)


def charrette(o, c, q):
    u = d(-0.238)
    v = u.cross(Y)
    solide(o, c, q + Y * 0.614, (2.826, 0.149, 1.634), BRUN, BOIS, u)
    for t in (-1, 1):
        a = q + Y * 0.548 + v * (1.019 * t) - u * 0.232
        anneau(o, a, u, Y, 0.566, 0.071, "a67844", BOIS, 22)
        anneau(o, a, u, Y, 0.634, 0.023, FER_NOIR, FER, 22)
        disque(o, a, v, 0.134, 0.401, BRUN, BOIS, 10)
        disque(o, a + v * (t * 0.199), v, 0.097, 0.083, FER_NOIR, FER, 8)
        for j in range(10):
            o.poutre(a, a + (u * cos(j * tau / 10) + Y * sin(j * tau / 10)) * 0.538, 0.051, "b99055")
        for j in range(2):
            o.bloc(
                q + v * t * 0.787 + Y * (0.812 + j * 0.212),
                (2.766, 0.164, 0.071),
                "a47642",
                BOIS,
                equerre(u),
            )
        for j in (-1, 0, 1):
            o.bloc(
                q + u * (1.226 * j) + v * t * 0.852 + Y * 0.843,
                (0.104, 0.832, 0.117),
                BRUN,
                BOIS,
                equerre(u),
            )
        o.poutre(q + u * 1.1 + v * (t * 0.57) + Y * 0.556, q + u * 3.324 + v * t * 0.57, 0.139, BRUN)
    for i in range(10):
        a = q + u * ((i % 5 - 2) * 0.487) + v * ((i // 5 - 0.5) * 0.598)
        o.boule(a + Y * (1.011 + 0.058 * sin(i)), (0.346, 0.327, 0.713), "d6ab50", CHAUME, 7, 4)
        anneau(o, a + Y * 1.011, u, Y, 0.341, 0.021, BRUN, BOIS, 12)
        for j in range(6):
            b = a + Y * 1.214 + u * (0.19 * sin(i * j * 3.54))
            o.fut(
                b,
                b + v * (0.693 * sin(j * 3.511)) + Y * (0.098 * cos(i * 2.7 + j) + 0.251),
                0.017,
                0.008,
                "dbb463",
                CHAUME,
                4,
            )


def pre(g, o, c, espace):
    charrette(o, c, p(*espace.pied(-5.0, 3.4)))
    espace.reserver(-5.0, 3.4, 3.8)
    for a, b, n, angle in [(-17.0, -3.0, 5, 1.04), (2.0, 16.0, 6, 0.48), (17.0, 6.0, 4, -0.78)]:
        u = d(angle)
        v = u.cross(Y)
        base = p(*espace.pied(a, b))
        for i in range(n):
            pos = base + u * (2.832 * i)
            espace.cases.reserver(pos.x, pos.z, 1.614)
            o.fut(pos - Y * 0.2, pos + Y * (1.09 + 0.083 * sin(i)), 0.095, 0.079, BRUN, TRONC, 8)
            c.fut(pos - Y * 0.18, pos + Y * 1.067, 0.096, 0.071, BRUN, TRONC, 6)
            mousse(o, pos, u, 17, 114 + i)
            if i:
                for y in (0.42, 0.87):
                    for out in (o, c):
                        out.poutre(pos + Y * y, pos - u * 2.832 + Y * (y + 0.057), 0.094, BOIS_USE)
            if i < n - 1 and a != 17.0:
                j = pos + u * 1.417 - v * 1.139
                solide(o, c, j + Y * 0.146, (1.107, 0.351, 1.061), BRUN, BOIS, u)
                for k in range(11):
                    disque(
                        o,
                        j + Y * (0.373 + k * 0.073),
                        Y,
                        0.454 * (1.0 - 0.531 * (k / 11) ** 3),
                        0.084,
                        "d3a457" if k % 2 else "c4994e",
                        CHAUME,
                        14,
                    )
                disque(o, j + Y * 1.175, Y, 0.213, 0.104, BOIS_USE, BOIS, 10)
                disque(o, j + Y * 0.524 - v * 0.451, v, 0.077, 0.064, "543526", BOIS, 10)
