"""Lest et tension des bannes. Les replis suivent les points d'amarrage."""

from math import cos, sin, pi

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
    (12.397, 14.812, 1.684, 3.994, 2.606, ("1c466d",), 0.094, 0.0),
]


def corde(m, p, q, r=0.009, ton=CHANVRE):
    m.fut(p, q, r, r, ton, BOIS, m.echelle(5, 4, 3), cap=False)


def montant(m, x, z, y, p):
    """Les deux ferrures de la banne bleue portent sur le comptoir derrière les fruits."""
    couleur = "2f4035"
    m.fut((x, 0.965, z), (x, y + 0.204, z), 0.035, 0.027, couleur, FER, 12)
    if m.pres:
        m.bloc((x, 0.994, z), (0.177, 0.043, 0.177), "513d2d", FER)
        for i, col in ((1.046, couleur), (y - 0.078, couleur), (y + 0.028, "947854"), (y + 0.073, couleur)):
            m.couronne(x, i, z, 0.042, 0.034, col, LAITON, 12)
        m.boule((x, y + 0.212, z), (0.033, 0.063, 0.033), couleur, FER, 10)
        for s in (-0.058, 0.058):
            for t in (-0.058, 0.058):
                m.couronne(x + s, 1.015, z + t, 0.011, 0.014, "b59863", LAITON, 6)
    corde(m, p, (x, y + 0.054, z), 0.010)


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
        return y - (0.161 if indice == 6 and z == z1 else 0.0)

    def support(v, d=0.0):
        if indice == 6:
            # La couture remonte à gauche et le pan droit prend du ventre, les quatre coins restent fixes.
            return front - 0.03, haut - 0.291 * v + d, 12.856 + 3.99 * v
        return signe * (front - 0.03), haut + d, z0 + (z1 - z0) * v

    for j, z in enumerate((z0, z1)):
        if indice != 6:
            corde(m, support(j, 0.31), (x, y + 0.021, z))
            continue
        patte = (2.751, 2.969 - 0.244 * j, 12.118 + 3.301 * j)
        montant(m, patte[0], patte[2], patte[1], support(j, 0.117))
        if j == 1:
            for hauteur in (3.882, 4.264):
                m.bloc((front - 0.019, hauteur, 16.015), (0.128, 0.073, 0.136), "473a36", FER)
            m.fut((front - 0.051, 3.664, 16.015), (front - 0.051, 4.427, 16.015), 0.034, 0.022, "2f4035", FER, 9)
        m.fut(
            (patte[0], patte[1] - 0.084, patte[2]), (x, fixation(z) - 0.016, z), 0.024, 0.018, "413930", FER, 8
        )
        m.fut(
            (patte[0], patte[1] - 0.214, patte[2]),
            (x + 0.241, fixation(z) + 0.048, z + (0.128 if j else -0.061)),
            0.014,
            0.012,
            "756046",
            FER,
            8,
        )
        corde(m, (patte[0], patte[1] + 0.163, patte[2]), (x, fixation(z), z))
    m.fut(
        (x, fixation(z0) - 0.017, z0 - 0.041),
        (x, fixation(z1) - 0.017, z1 + 0.041),
        0.007,
        0.007,
        "354049" if indice == 6 else CHANVRE,
        BOIS,
        9,
    )
    m.fut(
        support(-0.027, -0.007),
        support(1.027, -0.007),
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
        charge = (1.0 + 0.891 * max(0.0, (v - 0.739) / 0.261) ** 1.541) if indice == 3 else 1.0
        if indice == 6:
            fx, fy, fz = support(v)
            ondule = (
                0.09 * sin(pi * v) * sin(pi * u) * (sin(10.3 * v + u * 2.7) + 0.63 * cos(18.9 * v - u * 4.8))
            )
            return (
                fx + (x - fx) * u,
                fy + (y - 0.161 * v - fy) * u - sag * drap + ondule - 0.015 * u * ondulation,
                fz + (z0 + (z1 - z0) * v - fz) * u + 0.774 * drap * v**3,
            )
        return (
            signe * (front + (a - front) * u) + (ride * 1.54 + pli) * r,
            y
            + (haut - y) * (1 - u)
            - sag * drap
            + (drap * ride + pli * 0.481 - 0.054 * u) * ondulation
            + (0.209 * u * v**4 if indice == 3 else 0.0)
            - retombant * r * charge
            + 0.023 * r * sin(v * pi * 7 + indice),
            z0 + (z1 - z0) * v + (0.5 - v) * 0.133 * drap,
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
            corde(
                m,
                voile(j / T, v),
                voile((j + 1) / T, v),
                0.009 if indice == 6 else 0.011,
                BLEU if indice == 6 else LIN,
            )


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
            (0.064, 0.312, 0.423, (ANIS, LIN, "62924e", LIN, ANIS, LIN, ANIS, LIN)),
            (0.691, 0.893, 0.571, ("739845", LIN, "477142", LIN, ANIS, LIN, "578746", LIN)),
        ],
    )
    poignee(
        m,
        (-4.178, 2.923, 5.571),
        (3.71, 2.813, 4.877),
        0.181,
        [
            (0.021, 0.323, 0.334, (ANIS, LIN, OCRE)),
            (0.336, 0.478, 0.812, (LIN,)),
            (0.693, 0.927, 0.262, (BLEU, "43889e")),
        ],
    )
    poignee(
        m,
        (-3.263, 3.711, -5.628),
        (3.562, 3.419, -5.486),
        0.314,
        [(0.144, 0.399, 0.603, (LIN, "d8ccad", LIN, LIN, "ead6c1", LIN))],
    )
