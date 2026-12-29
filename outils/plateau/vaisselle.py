"""Petites formes tournées pour les intérieurs du premier plateau.

Les silhouettes se lisent à quelques centimètres. Les profils reviennent
sous la lèvre, y compris pour les tasses et les bols déjà remplis.
"""

from math import sin, cos, pi, tau, sqrt
from random import Random

from maillage import BOIS, FER, LAITON, ÉMAIL, TERRE, ÉTOFFE, PATE, TOILE, FRUIT
from profils import tour, cercle

PORCELAINE = "fffcf0"
FILET = "958a75"
DESSOUS = "633f2e"
SOUCOUPE = "f1eee1"


def filet(m, x, y, z, r, c=FILET, e=0.0016):
    if m.pres:
        cercle(m, (x, y, z), r, e, c, LAITON, m.echelle(28, 14, 9), frontal=False, pans=4)


def tasse(m, x, z, a, remplie):
    n = m.echelle(26, 12, 8)
    with m.repere(x, 0, z, a):
        tour(
            m,
            (0, 0, 0),
            [(0.001, 0.041), (0.004, 0.045), (0.017, 0.087), (0.022, 0.086), (0.012, 0.06), (0.006, 0.026)],
            SOUCOUPE,
            ÉMAIL,
            n,
            boucher=True,
        )
        filet(m, 0, 0.021, 0, 0.086)
        pr = [
            (0.006, 0.029),
            (0.009, 0.032),
            (0.014, 0.028),
            (0.021, 0.033),
            (0.042, 0.046),
            (0.067, 0.051),
            (0.076, 0.056),
            (0.078, 0.055),
            (0.077, 0.053),
            (0.063, 0.048),
            (0.039, 0.042),
            (0.019, 0.024),
        ]
        if not m.pres:
            pr = [(0.007, 0.03), (0.035, 0.041), (0.079, 0.056), (0.073, 0.051), (0.026, 0.023)]
        tour(m, (0, 0, 0), pr, PORCELAINE, ÉMAIL, n, boucher=True)
        filet(m, 0, 0.076, 0, 0.0557)
        if remplie:
            m.couronne(0, 0.067, 0, 0.048, 0.002, "854333", TERRE, n)
        if m.pres:
            pts = [
                (-0.046 - 0.037 * sin(pi * i / 14), 0.046 + 0.021 * cos(pi * i / 14), -0.006) for i in range(15)
            ]
            pts[-1] = (-0.032, 0.023, -0.006)
            m.courbe(pts, 0.0045, PORCELAINE, ÉMAIL, n=6, lisser=True)
            m.fut((0.011, 0.019, 0.036), (0.077, 0.022, 0.063), 0.0025, 0.0017, "b2ae99", FER, 6)
            m.boule((0.077, 0.022, 0.063), (0.005, 0.0019, 0.004), FILET, FER, 6, 3)


def verseuse(m):
    """Pied, ventre, col, couvercle, poucier, bec ouvert et anse en ruban."""
    n = m.echelle(42, 17, 9)
    profil = [
        (0.002, 0.043),
        (0.007, 0.053),
        (0.014, 0.054),
        (0.017, 0.049),
        (0.026, 0.059),
        (0.053, 0.081),
        (0.084, 0.087),
        (0.102, 0.087),
        (0.138, 0.078),
        (0.165, 0.064),
        (0.196, 0.054),
        (0.221, 0.053),
        (0.246, 0.058),
        (0.253, 0.062),
        (0.259, 0.062),
        (0.261, 0.059),
        (0.259, 0.056),
    ]
    tour(m, (0, 0, 0), profil, PORCELAINE, ÉMAIL, n, boucher=True)
    filet(m, 0, 0.011, 0, 0.0535)
    filet(m, 0, 0.257, 0, 0.062)
    pr = [
        (0.261, 0.061),
        (0.267, 0.063),
        (0.271, 0.061),
        (0.272, 0.053),
        (0.284, 0.044),
        (0.29, 0.026),
        (0.292, 0.007),
    ]
    tour(m, (0, 0, 0), pr, SOUCOUPE, ÉMAIL, n, boucher=True)
    m.boule((0, 0.301, 0), (0.012, 0.019, 0.012), PORCELAINE, ÉMAIL, 16, 7)
    anse = [
        (0.054, 0.22, 0.0),
        (0.068, 0.244, 0.0),
        (0.094, 0.257, 0.0),
        (0.115, 0.249, 0.0),
        (0.119, 0.229, 0.0),
        (0.117, 0.196, 0.0),
        (0.109, 0.143, 0.0),
        (0.092, 0.12, 0.0),
        (0.076, 0.119, 0.0),
    ]
    m.courbe(
        anse, [0.016, 0.013, 0.012, 0.012, 0.013, 0.011, 0.01, 0.011, 0.015], SOUCOUPE, ÉMAIL, n=9, lisser=True
    )
    bec = [
        (-0.06, 0.107, 0.041),
        (-0.084, 0.124, 0.056),
        (-0.101, 0.157, 0.066),
        (-0.113, 0.196, 0.079),
        (-0.126, 0.223, 0.098),
        (-0.137, 0.234, 0.112),
        (-0.147, 0.238, 0.124),
    ]
    m.courbe(
        bec, [0.03, 0.024, 0.016, 0.013, 0.012, 0.014, 0.017], PORCELAINE, ÉMAIL, n=12, cap=False, lisser=True
    )
    m.fut((-0.144, 0.237, 0.119), (-0.148, 0.238, 0.125), 0.012, 0.013, "574334", TERRE, 10)


def bougeoir(m):
    patine = "b3904d"
    tour(
        m,
        (0, 0, 0),
        [
            (0.0, 0.068),
            (0.009, 0.072),
            (0.017, 0.061),
            (0.026, 0.036),
            (0.049, 0.021),
            (0.076, 0.016),
            (0.113, 0.015),
            (0.129, 0.021),
            (0.141, 0.02),
            (0.153, 0.012),
            (0.38, 0.011),
            (0.392, 0.027),
            (0.424, 0.034),
        ],
        patine,
        LAITON,
        18,
        boucher=True,
    )
    for s in (-1, 0, 1):
        a = 0.481 if s == 0 else 0.426
        if s:
            m.courbe(
                [
                    (s * 0.011, 0.331, 0),
                    (s * 0.039, 0.309, 0),
                    (s * 0.058, 0.306, 0),
                    (s * 0.076, 0.318, 0),
                    (s * 0.111, 0.362, 0),
                    (s * 0.111, 0.4, 0),
                ],
                0.0052,
                patine,
                LAITON,
                n=7,
                lisser=True,
            )
        m.moulure(0.111 * s, a, 0, 0.031, 0.061, patine, LAITON, 9)
        m.couronne(0.111 * s, a + 0.11, 0, 0.018, 0.182, "f4ebcd", PATE, 12)
        m.fut((0.111 * s, a + 0.201, 0.0), (0.111 * s + 0.004, a + 0.216, 0.003), 0.003, 0.002, "413220", FER, 5)


def the(m):
    with m.repere(-10.172, 0.787, 4.679, -0.592):
        verseuse(m)
    with m.repere(y=0.787):
        for x, z, a, k in [
            (-10.0, 4.46, 0.0, True),
            (-10.598, 3.892, 0.51, True),
            (-10.751, 4.938, -0.198, False),
            (-11.573, 4.41, 2.241, True),
            (-11.177, 3.68, 1.71, True),
        ]:
            tasse(m, x, z, a, k)


def gobelet(m, x, z):
    profil = [
        (0.002, 0.032),
        (0.007, 0.036),
        (0.111, 0.046),
        (0.114, 0.047),
        (0.115, 0.042),
        (0.102, 0.041),
        (0.016, 0.03),
    ]
    with m.repere(x, 0, z):
        tour(m, (0, 0, 0), [(h * 1.186, r * 1.191) for h, r in profil], "528ece", TOILE, 22, boucher=True)
        m.couronne(0, 0.0996, 0, 0.0481, 0.002, "81c6fa", TOILE, 20)
        cercle(m, (0, 0.134, 0), 0.0526, 0.0022, FILET, FER, 22, frontal=False, pans=4)


def bol(m, x, z, g, salade, grand=False):
    a = 1.316 if grand else 1.0
    with m.repere(x, 0, z):
        tour(
            m,
            (0, 0, 0),
            [
                (a * h, a * r)
                for h, r in [
                    (0.001, 0.043),
                    (0.006, 0.053),
                    (0.018, 0.064),
                    (0.056, 0.097),
                    (0.068, 0.102),
                    (0.071, 0.098),
                    (0.051, 0.091),
                    (0.021, 0.055),
                ]
            ],
            g.choice(("743d32", "674036", "734034", "6d3935")),
            TERRE,
            22,
            boucher=True,
        )
        if salade:
            m.couronne(0, 0.049, 0, 0.085, 0.007, "7fa239", FRUIT, 13)
            n = g.randint(12, 21)
            az = g.uniform(0, tau)
            for i in range(n):
                a = az + tau * 2.618 * i
                r = 0.064 * sqrt((i + 0.6) / n)
                t = g.choice(
                    ("91bd41", "aeda47", "669746", "92b634", "90bc4e", "cae476", "a3442f", "b13934", "e09f49")
                )
                m.boule(
                    (r * cos(a), 0.059 + 0.017 * g.random(), r * sin(a)),
                    (g.uniform(0.016, 0.022), g.uniform(0.012, 0.019), 0.017),
                    t,
                    FRUIT,
                    7,
                    4,
                )
        else:
            m.couronne(0, 0.055 * a, 0, 0.09 * a, 0.003, g.choice(("f0cf9a", "ebc396", "f6d794")), FRUIT, 21)
            for i in range(g.randint(3, 8)):
                m.bloc(
                    (g.uniform(-0.041, 0.039), 0.057 * a, g.uniform(-0.034, 0.041)),
                    (0.016, 0.006, 0.014),
                    g.choice(("bc5d38", "e77b53", "bc9849")),
                    FRUIT,
                )


def pain(m, x, z, a, g, double=False):
    with m.repere(x, 0.022 if double else 0.005, z, a):
        m.boule(
            (0, 0.042, 0),
            (0.079 if double else 0.098, 0.057, 0.054 if double else 0.073),
            g.choice(("e7bd77", "dcb67c", "e5c494")),
            PATE,
            15,
            8,
        )
        for k in (-1, 0, 1):
            m.courbe(
                [
                    (k * 0.036 - 0.014, 0.084, -0.037),
                    (k * 0.036, 0.099 - 0.004 * abs(k), -0.005),
                    (k * 0.036 + 0.014, 0.087, 0.033),
                ],
                0.0047,
                "ad835e",
                PATE,
                n=5,
                cap=False,
            )


def entree(m, x, z, k, g):
    """Assiette brune. Le motif bleu revient sur les gobelets."""
    with m.repere(x, 0, z, g.uniform(-0.121, 0.113)):
        tour(
            m,
            (0, 0, 0),
            [(0.002, 0.084), (0.009, 0.113), (0.028, 0.167), (0.033, 0.17), (0.038, 0.166), (0.018, 0.105)],
            DESSOUS,
            TERRE,
            25,
            boucher=True,
        )
        m.couronne(0, 0.019, 0, 0.139, 0.003, "794b44", TERRE, 24)
        # Tranche, quartier violet, un bouquet de feuilles.
        if k % 4 == 0:
            pain(m, -0.046, -0.042, -0.623, g, True)
            pain(m, 0.045, 0.044, -0.812, g, True)
        else:
            m.boule(
                (0.01, 0.036, -0.032),
                (0.089, 0.021, 0.049),
                g.choice(("95423f", "b0684d", "b76456")),
                FRUIT,
                15,
                6,
            )
            m.boule(
                (0.012, 0.051, -0.031),
                (0.077, 0.01, 0.037),
                g.choice(("d27272", "e58e7a", "c57062")),
                FRUIT,
                15,
                5,
            )
            m.courbe(
                [(-0.082, 0.041, 0.015), (-0.061, 0.042, 0.063), (-0.028, 0.042, 0.074), (0.027, 0.047, 0.068)],
                [0.008, 0.022, 0.021, 0.009],
                g.choice(("5c4d83", "795692", "453774")),
                FRUIT,
                n=7,
            )
            for i in (-1, 0, 1):
                m.boule(
                    (-0.045 + i * 0.013, 0.061, 0.071 - i * 0.006), (0.008, 0.003, 0.004), "e0b7cd", FRUIT, 6, 3
                )
            for i in range(3):
                a = i * tau / 3 + g.uniform(-0.42, 0.42)
                m.boule(
                    (0.011 + 0.017 * cos(a), 0.065 + 0.002 * i, -0.028 + 0.017 * sin(a)),
                    (0.027, 0.007, 0.018),
                    ["569236", "39744c", "578837"][i],
                    FRUIT,
                    6,
                    3,
                )
        m.fut((0.196, 0.011, -0.076), (0.194, 0.016, 0.088), 0.005, 0.006, "c0b392", FER, 5)
        m.boule((0.196, 0.011, -0.091), (0.019, 0.007, 0.029), "a39c90", FER, 7, 3)


def chemin(m, x, w, prof):
    """Petits plis de l'étoffe qui reviennent sur les coins de la table."""
    g = Random(round(1357 * x))
    larg = w * 0.438
    marge = prof * 0.5 - 0.041
    teinte = g.choice(("f0de92", "f9e89e", "eae6a1", "fff1b7"))
    for s in (-1, 1):
        a, b = -larg, larg
        m.face(
            [(x + a, 0.0045, 0.0), (x + b, 0.0045, 0.0), (x + b, 0.0045, s * marge), (x + a, 0.0045, s * marge)][
                ::-s
            ],
            teinte,
            ÉTOFFE,
        )
        for h in (-1, 1):
            u = x + h * larg
            m.face([(u, 0.0045, 0), (u + h * 0.027, 0.001, s * 0.316), (u, 0.0045, s * marge)], teinte, ÉTOFFE)
        for j in range(3):
            u = x + g.uniform(-0.91, 0.73) * larg
            m.face(
                [
                    (u, 0.005, s * (marge - 0.004)),
                    (u + 0.037, 0.006, s * (marge - 0.021)),
                    (u + 0.059, 0.005, s * (marge - g.uniform(0.037, 0.139))),
                ],
                "dac680",
                ÉTOFFE,
            )
        if not m.pres:
            continue
        m.bloc((x, 0.005, s * (marge - 0.014)), (larg * 1.94, 0.002, 0.003), "d6b869", ÉTOFFE)


def tabler(m, largeur, prof, k):
    n = round(largeur / 0.8)
    d = largeur / n
    for j in range(n):
        x = (j + 0.5 - n * 0.5) * d
        chemin(m, x, d, prof)
        if not m.pres:
            continue
        for s in (-1, 1):
            g = Random(k * 1714 + j * 19 + s)
            with m.repere(x, 0.005, s * (prof - 1.103) * 0.441, 0.0 if s == 1 else pi):
                entree(
                    m,
                    g.uniform(-0.014, 0.006),
                    g.uniform(0.267, 0.312),
                    (j + 2 * s + (1 if s == 1 else 0)) if k == 0 else (j + 1 if s < 0 else j + 3),
                    g,
                )
                gobelet(m, 0.218 + g.uniform(0.041, 0.064), g.uniform(0.093, 0.154))
                bol(m, -0.294, 0.172 + g.random() * 0.084, g, (j * 5 + k + s) % 4 != 1)
                if (j * 7 + k + s) % 4 == 0:
                    pain(m, 0.312, 0.412, g.uniform(-pi, pi), g)
    if not m.pres:
        return
    # Une soupière et une corbeille dans l'axe du service des grandes tables.
    if prof > 1.5:
        g = Random(4648)
        with m.repere(y=0.005):
            bol(m, 1.874, -0.012, g, False, True)
            bol(m, -1.49, 0.008, g, False, True)
            for x in (-0.98, 0.173, 1.18):
                with m.repere(x, 0.0, 0.029):
                    corbeille(m, g)
        for x in (-0.219, 0.756):
            with m.repere(x, 0.005, -0.076):
                clochette(m)
    elif k == 1:
        with m.repere(d, 0.005, 0.0):
            clochette(m)
    else:
        clochette(m)


def corbeille(m, g):
    """Assiette de petits pains entre deux rangées de couverts."""
    tour(
        m,
        (0, 0, 0),
        [(0.002, 0.119), (0.026, 0.181), (0.054, 0.192), (0.051, 0.183), (0.014, 0.116)],
        "99643e",
        BOIS,
        24,
        boucher=True,
    )
    for i in range(4):
        a = i * pi / 2 + 0.427
        with m.repere(y=0.014 + g.random() * 0.013):
            pain(m, 0.091 * cos(a), 0.091 * sin(a), a + pi * 0.43, g, True)
    with m.repere(y=0.096):
        pain(m, 0.002, -0.004, 1.661, g, True)


def clochette(m):
    # Une petite suspension de table à deux montants.
    m.bloc((0, 0.019, 0.0), (0.14, 0.032, 0.118), "70563d", BOIS)
    for s in (-1, 1):
        for d in (-1, 1):
            m.fut((s * 0.062, 0.023, d * 0.049), (0, 0.224, d * 0.021), 0.004, 0.003, "6f5939", FER, 5)
    m.fut((0, 0.223, -0.027), (0, 0.223, 0.027), 0.004, 0.005, FILET, FER, 6)
    m.boule((0, 0.198, 0.0), (0.013, 0.029, 0.013), FILET, LAITON, 6, 4)
