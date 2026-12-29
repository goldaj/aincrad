"""Lest et tension des bannes. Les replis suivent les points d'amarrage."""

from math import cos, sin, pi
from bati_halle import niveau
from halle_plan import ETALS
from maillage import BOIS, FER, LAITON, ÉTOFFE, melange

CHANVRE = "705741"
LIN = "fff4da"
BLEU = "214875"
OCRE = "e7843e"
ANIS = "96ac62"
ORANGE = "da6035"
# extrémités, avancée du rideau, fixation haute, ourlet, gamme, flèche,
# suspente basse en feston ou chute rectangulaire
STORES = [
    (2.48, 5.299, 0.922, 2.486, 2.046, (LIN, "aa9474"), 0.099, 0.0),
    (6.892, 10.719, 1.34, 2.798, 2.042, ("e1c47f", LIN, "d9b056"), 0.197, 0.057),
    (11.727, 15.283, 1.863, 3.396, 2.132, ("49774a", "5fa052"), 0.132, 0.184),
    (16.153, 20.239, 1.863, 2.771, 2.123, (LIN, "a3c691", "bee6c8", LIN, LIN, LIN), 0.106, 0.284),
    (4.036, 7.857, 1.266, 2.952, 2.284, ("e2d6be", "c7a773"), 0.183, 0.041),
    (8.278, 9.248, 1.802, 3.188, 2.521, ("3676ad", BLEU), 0.211, 0.0),
    (12.395, 14.824, 1.684, 3.936, 2.527, (BLEU,), 0.068, 0.0),
]


def corde(m, p, q, r=0.009, ton=CHANVRE):
    m.fut(p, q, r, r, ton, BOIS, m.echelle(5, 4, 3), cap=False)


def montant(m, x, z, y, p):
    couleur = "364039" if x > 0 else "6b4025"
    m.fut((x, niveau(z), z), (x, y + 0.294, z), 0.033, 0.026, couleur, FER, 10)
    if m.pres:
        for i, col in ((0.108, couleur), (y - 0.06, "a78648"), (y + 0.049, "a78648"), (y + 0.258, couleur)):
            m.couronne(x, i, z, 0.041, 0.039, col, LAITON, 10)
        m.boule((x, y + 0.304, z), (0.031, 0.061, 0.031), couleur, FER, 8)
    if p:
        corde(m, p, (x, y + 0.088, z), 0.013)


def store(m, indice):
    signe, front, *_ = ETALS[indice]
    z0, z1, a, haut, y, palette, sag, retombant = STORES[indice]
    x = signe * a
    if not m.lisible:
        m.face(
            [(x, y, z0), (x, y, z1), (signe * front, haut, z1), (signe * front, haut, z0)], palette[0], ÉTOFFE
        )
        return
    for z in (z0, z1):
        if indice in (0, 1, 2, 3, 4, 5):
            corde(m, (signe * (front - 0.035), haut + 0.31, z), (x, y + 0.021, z))
            continue
        montant(m, x, z, y, (signe * (front - 0.035), haut + 0.31, z + 0.926))
    m.fut((x, y - 0.017, z0 - 0.073), (x, y - 0.017, z1 + 0.073), 0.007, 0.007, CHANVRE, BOIS, 9)
    m.fut(
        (signe * (front - 0.03), haut - 0.007, z0 - 0.14 + (0.926 if indice == 6 else 0.0)),
        (signe * (front - 0.03), haut - 0.007, z1 + 0.14 + (0.926 if indice == 6 else 0.0)),
        0.036,
        0.036,
        CHANVRE,
        BOIS,
        8,
    )

    def voile(u, v, r=0.0):
        # garde un bord net aux trois coins, le pan du milieu est détendu
        ondulation = sin(v * pi)
        drap = 4.0 * u * (1.0 - u)
        ride = 0.027 * sin(v * 13.0 + u * 4.97 + indice) + 0.038 * sin(v * 26.0 - u * 3.1)
        pli = 0.033 * sin(v * 51.7 + u * 3.36) * (0.52 + 0.48 * cos(v * pi * 2.0))
        return (
            signe * (front + (a - front) * u) + (ride + pli) * r,
            y
            + (haut - y) * (1 - u)
            - sag * drap
            + (drap * ride + pli * 0.481 - (0.065 if indice == 6 else 0.072) * u) * ondulation
            - retombant * r
            + 0.036 * r * sin(v * pi * 7 + indice),
            z0 + (z1 - z0) * v + (1.0 - u) * (0.926 if indice == 6 else 0.0) + (0.5 - v) * 0.133 * drap,
        )

    n = len(palette)
    N = max(2, m.echelle(32, 10, 3) // n) * n
    T = m.echelle(12, 5, 1)
    for i in range(N):
        v, w = i / N, (i + 1) / N
        ton = palette[n * i // N]
        for j in range(T):
            u, b = j / T, (j + 1) / T
            m.face(
                [voile(u, v), voile(b, v), voile(b, w), voile(u, w)],
                melange(ton, 1.0 + 0.041 * cos(22.0 * v - 2.0 * u)),
                ÉTOFFE,
                [(v * 2, u), (v * 2, b), (w * 2, b), (w * 2, u)],
            )
        if retombant:
            m.face(
                [voile(1, v), voile(1, w), voile(1, w, 1), voile(1, v, 1)],
                ton,
                ÉTOFFE,
                [(v, 0), (w, 0), (w, 1), (v, 1)],
            )
        if m.pres:
            if retombant:
                corde(m, voile(1, v, 1), voile(1, w, 1), 0.006, ton)
            corde(m, voile(1, v), voile(1, w), 0.012, ton)
    for v in (0.0, 1.0):
        for j in range(T):
            corde(m, voile(j / T, v), voile((j + 1) / T, v), 0.011, LIN)


def poignee(m, l, r, fl, groupes):
    """Les bandes de couleur sont cousues le long de la corde porteuse."""

    def f(v, h=0.0):
        x, y, z = [a + (b - a) * v for a, b in zip(l, r)]
        return (
            x + 0.132 * h * sin(v * 5.66),
            y - 4.0 * fl * v * (1.0 - v) - h,
            z + 0.234 * h * (0.5 + 0.5 * cos(v * 22.34)),
        )

    n = m.echelle(23, 9, 4)
    for i in range(n):
        corde(m, f(i / n), f((i + 1) / n), 0.008)
    for t, b, h, badges in groupes:
        k = len(badges)
        for i, ton in enumerate(badges):
            a, c = t + (b - t) * i / k, t + (b - t) * (i + 1) / k
            n = 3 if m.pres else 1
            for j in range(n):
                u, d = a + (c - a) * j / n, a + (c - a) * (j + 1) / n
                p = h * (1.0 + 0.021 * sin((i + j) * 4.0))
                m.face([f(u), f(u, p), f(d, p), f(d)], ton, ÉTOFFE, [(0, 1), (0, 0), (1, 0), (1, 1)])


def toiles(m):
    for i in range(len(STORES)):
        store(m, i)
    if not m.lisible:
        return
    # Pan de soie au-dessus des tables de l'ouest, décroché des toiles basses.
    rouge = "bd3659"
    for j in range(7):
        a, b = 18.724 + j * 0.202, 18.724 + (j + 1) * 0.202
        col = (ORANGE, OCRE, "ffcc60", OCRE, LIN, "d79537", LIN)[j]
        bas = (2.561, 2.202 + j * 0.029)
        m.face(
            [(-4.413, bas[0], a), (-1.727, bas[1], a), (-1.727, bas[1] + 0.029, b), (-4.413, bas[0], b)],
            "8b3120",
            ÉTOFFE,
        )
        m.face(
            [(-1.727, bas[1], a), (-1.699, 2.679, a), (-1.699, 2.679, b), (-1.727, bas[1] + 0.029, b)],
            col,
            ÉTOFFE,
        )
        if m.pres and j in (0, 6):
            corde(m, (-4.413, bas[0], a), (-1.699, 2.679, a), 0.006)
    poignee(
        m,
        (-4.275, 3.311, 17.327),
        (3.748, 6.343, 15.892),
        0.18,
        [
            (0.129, 0.197, 0.313, (LIN, rouge, rouge, LIN, LIN, rouge, rouge, LIN)),
            (0.457, 0.611, 0.324, (LIN, rouge, rouge, LIN, LIN, BLEU, LIN, rouge, LIN, BLEU, LIN)),
        ],
    )
    poignee(
        m,
        (-4.483, 5.982, 8.314),
        (3.409, 4.34, 8.169),
        0.414,
        [
            (0.041, 0.276, 0.479, (ANIS, LIN, "62924e", LIN, ANIS, LIN, ANIS, LIN)),
            (0.716, 0.976, 0.506, ("739845", LIN, "477142", LIN, ANIS, LIN, "578746", LIN)),
        ],
    )
    poignee(
        m,
        (-4.178, 2.923, 5.571),
        (3.71, 2.587, 4.877),
        0.181,
        [
            (0.021, 0.312, 0.576, (ANIS, LIN, OCRE)),
            (0.33, 0.446, 0.719, (LIN,)),
            (0.596, 0.892, 0.424, (BLEU, "43889e")),
        ],
    )
    poignee(
        m,
        (-3.263, 3.711, -5.628),
        (3.562, 3.419, -5.486),
        0.314,
        [(0.106, 0.617, 0.981, (LIN, "ba543b", LIN, LIN, "bc503f", LIN))],
    )
