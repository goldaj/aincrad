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
    (16.153, 19.505, 1.876, 2.823, 2.026, (LIN, "90bf77", "a5ca8d", LIN, LIN, LIN), 0.119, 0.247),
    (4.036, 7.857, 1.266, 2.952, 2.284, ("e2d6be", "c7a773"), 0.183, 0.041),
    (8.278, 9.248, 1.802, 3.188, 2.521, ("3676ad", BLEU), 0.211, 0.0),
    (12.407, 14.812, 1.684, 3.992, 2.504, (BLEU,), 0.111, 0.0),
]


def corde(m, p, q, r=0.009, ton=CHANVRE):
    m.fut(p, q, r, r, ton, BOIS, m.echelle(5, 4, 3), cap=False)


def montant(m, x, z, y, p):
    couleur = "364039" if x > 0 else "6b4025"
    m.fut((x, niveau(z), z), (x, y + 0.476, z), 0.033, 0.026, couleur, FER, 10)
    if m.pres:
        for i, col in ((0.108, couleur), (y - 0.06, "a78648"), (y + 0.049, "a78648"), (y + 0.258, couleur)):
            m.couronne(x, i, z, 0.041, 0.039, col, LAITON, 10)
        m.boule((x, y + 0.486, z), (0.031, 0.061, 0.031), couleur, FER, 8)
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

    def fixation(z):
        return y + ((0.102 if z == z0 else -0.035) if indice == 6 else 0.0)

    for z in (z0, z1):
        if indice in (0, 1, 2, 3, 4, 5):
            corde(m, (signe * (front - 0.035), haut + 0.31, z), (x, y + 0.021, z))
            continue
        montant(m, x, z, fixation(z), (signe * (front - 0.035), haut + 0.31, z + 1.203))
    m.fut(
        (x, fixation(z0) - 0.017, z0 - 0.041),
        (x, fixation(z1) - 0.017, z1 + 0.041),
        0.007,
        0.007,
        CHANVRE,
        BOIS,
        9,
    )
    m.fut(
        (signe * (front - 0.03), haut - 0.007, z0 - 0.14 + (1.203 if indice == 6 else 0.0)),
        (signe * (front - 0.03), haut - 0.007, z1 + 0.14 + (1.203 if indice == 6 else 0.0)),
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
        charge = (1.0 - 0.553 * sin(v * pi)) if indice == 3 and v > 0.71 else 1.0
        vrille = (0.102 - 0.137 * v) * u if indice == 6 else 0.0
        ventre = 0.836 * sin(u * pi) * (v**2.5) if indice == 6 else 0.0
        return (
            signe * (front + (a - front) * u) + (ride * 1.54 + pli) * r,
            y
            + (haut - y) * (1 - u)
            - sag * drap
            + (drap * ride + pli * 0.481 - (0.041 if indice == 6 else 0.054) * u) * ondulation
            + vrille
            - retombant * r * charge
            + 0.036 * r * sin(v * pi * 7 + indice),
            z0 + (z1 - z0) * v + (1.0 - u) * (1.203 if indice == 6 else 0.0) + (0.5 - v) * 0.133 * drap + ventre,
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
    if indice == 3:
        # Retour de lin tendu sur le petit côté, ourlé au niveau du premier pli.
        def joue(t, k):
            px, py, pz = voile(t, 1.0)
            b = sin(5.0 * pi * t) * sin(t * pi)
            y0 = voile(1, 1, 1)[1] + 0.043 * b - 0.024 * sin(pi * t)
            return px + k * (voile(1, 1, 1)[0] - x) * t**4, py * (1.0 - k) + y0 * k, pz + 0.071 * b * k

        for i in range(T):
            l, u = i / T, (i + 1) / T
            for j in range(4):
                t, r = j / 4, (j + 1) / 4
                m.face(
                    [joue(l, t), joue(l, r), joue(u, r), joue(u, t)],
                    melange(LIN, 0.946 + 0.036 * cos(l * 29.0 + t)),
                    ÉTOFFE,
                )
            corde(m, joue(l, 1), joue(u, 1), 0.007, "dcceae")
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
    # Cinq lés de soie cousus. Les coutures remontent vers le câble
    # tandis que le bord libre s'enroule, surtout près de la façade.
    rouge = "bd3659"
    cles = [
        (19.267, 2.218, 2.582),
        (19.507, 2.211, 2.586),
        (19.898, 2.233, 2.656),
        (20.194, 2.272, 2.733),
        (20.484, 2.381, 2.914),
        (20.791, 2.484, 3.012),
    ]
    teintes = ("d57627", "f2b755", "e3a748", "ffe7c0", "f0c582")

    def fronton(j, v, t):
        i, h, k = cles[j]
        b, a, c = cles[j + 1]
        z = i + (b - i) * v
        hauteur = h + (a - h) * v + (k - h + (c - k - a + h) * v) * t
        couture = sin(v * pi)
        drap = 0.021 * sin(9.0 * v + j * 1.7 + t * 0.85) + 0.017 * cos(t * 3.1)
        return (
            -1.677 - 0.025 * t + couture * (0.048 + drap),
            hauteur + (0.021 * t - 0.035) * couture,
            z + 0.017 * couture * t,
        )

    def envers(j, v, t):
        x, y, z = fronton(j, v, 0)
        return (
            x - (4.417 + x) * t,
            y + (0.66 + 0.012 * (j + v)) * t - 0.146 * t * (1.0 - t) + 0.04 * sin(v * pi) * sin(t * pi),
            z,
        )

    N = m.echelle(8, 3, 1)
    for j, col in enumerate(teintes):
        for i in range(N):
            v, b = i / N, (i + 1) / N
            for k in range(N):
                r, q = k / N, (k + 1) / N
                m.face(
                    [fronton(j, v, r), fronton(j, b, r), fronton(j, b, q), fronton(j, v, q)],
                    melange(col, 0.923 + 0.107 * sin(v * pi)),
                    ÉTOFFE,
                )
                m.face(
                    [envers(j, v, r), envers(j, v, q), envers(j, b, q), envers(j, b, r)],
                    melange("792925", 1.0 - 0.232 * sin(v * pi)),
                    ÉTOFFE,
                )
            if m.pres:
                corde(m, fronton(j, v, 1), fronton(j, b, 1), 0.01, "b98f73")
                corde(m, fronton(j, v, 0), fronton(j, b, 0), 0.007, "daa664")
        if m.pres:
            for k in range(N):
                corde(m, fronton(j, 0, k / N), fronton(j, 0, (k + 1) / N), 0.005, "96673f")
    # Un support continu porte le retour au-delà de l'angle.
    m.poutre((-4.416, 2.49, 18.19), (-4.416, 2.833, 20.887), 0.066, CHANVRE, BOIS, 0.069)
    m.poutre((-4.416, 2.11, 19.86), (-4.416, 2.819, 20.772), 0.073, CHANVRE, BOIS, 0.083)
    for j, v in ((0, 0.0), (4, 1.0)):
        corde(m, fronton(j, v, 1.0), envers(j, v, 1.0), 0.014)
        corde(m, fronton(j, v, 1.0), (-4.416, 3.04, 18.271 + 0.354 * j), 0.008)
    poignee(
        m,
        (-4.275, 3.311, 17.327),
        (3.748, 6.685, 15.892),
        0.18,
        [
            (0.129, 0.197, 0.313, (LIN, rouge, rouge, LIN, LIN, rouge, rouge, LIN)),
            (0.474, 0.629, 0.286, (LIN, rouge, rouge, LIN, LIN, "f9e3df", LIN, rouge, LIN, rouge, LIN)),
        ],
    )
    poignee(
        m,
        (-4.483, 5.982, 8.314),
        (3.409, 4.34, 8.169),
        0.414,
        [
            (0.036, 0.242, 0.463, (ANIS, LIN, "62924e", LIN, ANIS, LIN, ANIS, LIN)),
            (0.753, 0.957, 0.479, ("739845", LIN, "477142", LIN, ANIS, LIN, "578746", LIN)),
        ],
    )
    poignee(
        m,
        (-4.178, 2.923, 5.571),
        (3.71, 2.813, 4.877),
        0.181,
        [
            (0.021, 0.312, 0.576, (ANIS, LIN, OCRE)),
            (0.33, 0.446, 0.719, (LIN,)),
            (0.611, 0.876, 0.291, (BLEU, "43889e")),
        ],
    )
    poignee(
        m,
        (-3.263, 3.711, -5.628),
        (3.562, 3.419, -5.486),
        0.314,
        [(0.144, 0.399, 0.603, (LIN, "d8ccad", LIN, LIN, "ead6c1", LIN))],
    )
