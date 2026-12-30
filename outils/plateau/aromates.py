"""Objets de l’échoppe d’épices. Cônes, feuillages séchés, graines ou flacons selon la distance."""

from math import sin, cos, tau, pi, sqrt
from maillage import BOIS, LAITON, ÉMAIL, ÉTOFFE, FRUIT, GRÈS, CUIVRE, PATE, PETALE, melange
from mobilier_interieur import CHENE, NOYER, BRONZE, OR
from profils import tour, cercle
from fruiterie import feuille

COLORIS = ("b02d17", "da711c", "dbab27", "639149", "895f3a", "873443", "4c2b21", "dcbf84")
VERDE = "2c5e56"
FLACONS = ("365b53", "732f36", "99572e", "2a5061", "928350", "776379")
ROUGE = "912e24"


def mesure(m, j):
    """Le profil linéaire et les grains reprennent une même surface, jusque dans le plat de la cuillère."""
    ton = COLORIS[j]
    r = 0.341
    h = 0.251 + 0.119 * sin(1.947 * j) ** 2
    tour(
        m,
        (0, 0, 0),
        [
            (0, 0.152),
            (0.056, 0.178),
            (0.117, 0.156),
            (0.143, 0.234),
            (0.207, 0.287),
            (0.387, 0.341),
            (0.409, 0.337),
            (0.406, 0.314),
            (0.267, 0.282),
        ],
        (VERDE, "803c22", "c59455")[j % 3],
        ÉMAIL,
        25,
        boucher=True,
    )
    for y, rayon in ((0.049, 0.174), (0.173, 0.263), (0.338, 0.329), (0.391, 0.343)):
        cercle(m, (0, y, 0), rayon, 0.012, OR, LAITON, 25, frontal=False)
    m.disque(0, 0.271, 0.313, 0.046, BRONZE, LAITON, 4, 0.022)
    tour(
        m,
        (0, 0.38, 0),
        [(-0.032, 0.324), (0, 0.319), (h * 0.677, 0.117), (h * 0.907, 0.052), (h, 0.009)],
        ton,
        PATE,
        24,
        boucher=True,
        nuance=0.141,
    )
    for i in range(63):
        a = 2.397 * i
        u = 0.975 * sqrt((i + 0.5) / 63)
        q = 0.319 * u
        x, z = sin(a) * q, cos(a) * q
        r = 0.007 + 0.012 * m.r.random()
        m.boule(
            (x, 0.379 + (1 - u) * h, z),
            (r, 0.763 * r, r),
            melange(ton, 0.717 + 0.451 * sin(i * 3.1471 + j)),
            FRUIT,
            6,
            3,
        )
    if j % 2:
        m.boule((0.174, 0.464, 0.018), (0.081, 0.036, 0.049), BRONZE, LAITON, 12, 6)
        m.fut((0.184, 0.459, 0), (0.324, 0.824, -0.051), 0.014, 0.018, CHENE, BOIS, 9)
        m.boule((0.329, 0.827, -0.051), (0.026, 0.034, 0.027), OR, LAITON, 8, 6)


def piments(m, mode):
    """Une corde nouée qui porte des gousses recourbées, des piments roux ou de l’ail."""
    m.courbe(
        [
            (0, 0.033, 0),
            (0.046, -0.194, -0.017),
            (-0.034, -0.493, 0.051),
            (0.019, -0.874, 0.036),
            (0.019, -1.08, -0.021),
        ],
        [0.016, 0.013, 0.024, 0.021, 0.014],
        "b6924a",
        ÉTOFFE,
        7,
    )
    for j in range(3):
        feuille(m, (0, -0.223, 0.01), j * tau / 3, 0.226, -0.169, "708332")
    for j in range(16):
        a = 2.39 * j + 0.57
        c = "e2ca99" if mode == 2 else ("bc301c", "de4213", "9e2f17")[(j + mode) % 3]
        with m.repere(0.031 * sin(a), -0.258 - j * 0.052, 0.033 * cos(a), -a):
            m.courbe(
                [(0, 0.042, -0.051), (0.022, 0.035, 0.063), (0.016, 0, 0.101)],
                [0.011, 0.013, 0.026],
                "666333",
                BOIS,
                6,
            )
            if mode == 2:
                for k in range(5):
                    w = tau * k / 5.0
                    m.boule(
                        (0.037 * cos(w), -0.069, 0.117 + 0.037 * sin(w)), (0.046, 0.089, 0.046), c, FRUIT, 7, 5
                    )
            else:
                x = 0.058 * cos(3.616 * j)
                m.courbe(
                    [
                        (0.016, 0, 0.101),
                        (x, -0.041, 0.124),
                        (x, -0.134, 0.179),
                        (0.011, -0.211, 0.191),
                        (-0.051, -0.241, 0.231),
                    ],
                    [0.041, 0.069, 0.057, 0.032, 0.006],
                    c,
                    FRUIT,
                    9,
                    lisser=True,
                )
            if not j % 5:
                feuille(m, (0.011, -0.004, 0.064), 1.467, 0.194, -0.125, "718746")
    cercle(m, (0, 0.0, 0), 0.067, 0.014, BRONZE, LAITON, 16)


def herbes(m, j):
    """Tiges liées et fleurettes distinctes au revers de chaque bouquet."""
    m.fut((0, -0.411, 0), (0, 0.0, 0), 0.014, 0.011, CHENE, BOIS, 7)
    for i in range(9):
        a = 2.395 * i
        x, z = sin(a) * 0.192, cos(a) * 0.192
        q = 0.316 * cos(i * 3.21 + j)
        h = 0.891 + 0.163 * q - 0.127 * abs(sin(i))
        m.courbe(
            [(0.033 * sin(i), -0.156, 0.039 * cos(i)), (0, -0.296, 0), (x, -h, z)],
            [0.009, 0.013, 0.011],
            "698137",
            BOIS,
            5,
        )
        for k in range(4):
            t = 0.251 + 0.163 * k
            feuille(
                m,
                (x * t, -0.296 - t * (h - 0.296), t * z),
                pi * 0.5 - a + 0.397 * k,
                0.192,
                -0.133,
                "758936" if i % 2 else "889147",
            )
        for k in range(7):
            t = tau * k / 7
            m.boule(
                (x + 0.043 * sin(t), -h - 0.068, z + 0.048 * cos(t)),
                (0.031, 0.084, 0.031),
                ("c89c39", "a4567a", "82618f", "bf6e38")[j],
                PETALE,
                6,
                4,
            )
        m.boule((x, -h - 0.139, z), (0.042, 0.023, 0.042), "e1c47b", PETALE, 7, 4)
    m.couronne(0, -0.241, 0, 0.047, 0.063, ROUGE, ÉTOFFE, 10)
    cercle(m, (0, 0.0, 0), 0.062, 0.014, BRONZE, LAITON, 16)


def flacon(m, j):
    r = 0.142
    h = 0.304 + 0.05 * sin(j)
    ton = FLACONS[j]
    tour(
        m,
        (0, 0, 0),
        [
            (0, r * 0.78),
            (0.037, r),
            (0.81 * h, r),
            (h, 0.071),
            (h + 0.107, 0.069),
            (h + 0.127, 0.084),
            (h + 0.146, 0.067),
        ],
        ton,
        ÉMAIL,
        16,
        boucher=True,
    )
    for v, u in ((0.049, r), (0.757 * h, r), (h + 0.108, 0.081)):
        cercle(m, (0, v, 0), u, 0.009, OR, LAITON, 16, frontal=False)
    m.fut((0, h + 0.114, 0), (0, h + 0.196, 0), 0.052, 0.061, "a67442", BOIS, 11)
    m.disque(0, h * 0.442, r, 0.074, "e5c498", ÉTOFFE, 8, 0.014)
    m.disque(0, h * 0.442, r + 0.011, 0.057, ton, ÉMAIL, 4 + j, 0.014)
    m.disque(0, h * 0.442, r + 0.021, 0.018, OR, LAITON, 5, 0.008)


def pilon(m):
    """Bol en pierre et pilon lourd, restes d’épices au fond."""
    tour(
        m,
        (0, 0, 0),
        [
            (0, 0.211),
            (0.056, 0.254),
            (0.108, 0.214),
            (0.182, 0.291),
            (0.268, 0.34),
            (0.469, 0.397),
            (0.548, 0.369),
            (0.568, 0.321),
            (0.487, 0.317),
            (0.263, 0.207),
            (0.187, 0.039),
        ],
        "837363",
        GRÈS,
        31,
        boucher=True,
        nuance=0.077,
    )
    for v, r in ((0.057, 0.249), (0.481, 0.388)):
        cercle(m, (0, v, 0), r, 0.019, BRONZE, LAITON, 31, frontal=False)
    m.couronne(0, 0.298, 0, 0.218, 0.019, "9a4722", PATE, 22)
    m.boule((-0.117, 0.336, -0.042), (0.139, 0.134, 0.139), "5c5144", GRÈS, 13, 7)
    m.fut((-0.117, 0.311, -0.046), (0.424, 0.981, 0.085), 0.083, 0.062, "726356", GRÈS, 13)
    m.boule((0.414, 0.966, 0.083), (0.087, 0.091, 0.087), BRONZE, LAITON, 13, 7)


def moulin(m):
    """Petit moulin à tiroir. La manivelle est sur le même axe que les meules."""
    for k in (-1, 1):
        m.taille_douce((0, 0.407 + 0.354 * k, 0), (1.321, 0.108, 0.961), NOYER, BOIS)
        m.taille_douce((k * 0.536, 0.387, 0), (0.127, 0.694, 0.876), CHENE, BOIS)
        for j in (-1, 1):
            m.bloc((k * 0.557, 0.405, j * 0.453), (0.071, 0.621, 0.038), BRONZE, LAITON)
            for v in (0.162, 0.65):
                m.disque(k * 0.558, v, j * 0.48, 0.023, OR, LAITON, 8, 0.029)
    m.taille_douce((0, 0.368, 0), (1.008, 0.479, 0.891), VERDE, BOIS, k=2)
    m.taille_douce((0, 0.376, 0.461), (0.831, 0.349, 0.067), NOYER, BOIS, k=2)
    m.taille_douce((0, 0.379, 0.507), (0.728, 0.241, 0.074), ROUGE, BOIS, k=2)
    m.disque(0, 0.387, 0.568, 0.091, OR, LAITON, 10, 0.083)
    m.boule((0, 0.383, 0.634), (0.077, 0.071, 0.061), BRONZE, LAITON, 10, 7)
    for i in range(2):
        m.couronne(0, 0.893 + i * 0.176, 0, 0.446, 0.173, "7c6a5a", GRÈS, 26)
    tour(
        m,
        (0, 1.173, 0),
        [
            (-0.052, 0.499),
            (0.015, 0.461),
            (0.154, 0.173),
            (0.296, 0.186),
            (0.441, 0.406),
            (0.522, 0.414),
            (0.536, 0.384),
            (0.398, 0.272),
            (0.267, 0.114),
        ],
        "bb683c",
        CUIVRE,
        28,
        boucher=True,
    )
    for v, r in ((0.847, 0.449), (1.138, 0.468), (1.647, 0.413)):
        cercle(m, (0, v, 0), r, 0.019, BRONZE, LAITON, 27, frontal=False)
    m.couronne(0, 1.63, 0, 0.354, 0.019, "775432", PATE, 23)
    for i in range(87):
        a = i * 2.39
        u = 0.314 * sqrt(i / 87)
        m.boule(
            (u * sin(a), 1.649 + 0.031 * cos(i * 2.601), u * cos(a)),
            (0.032, 0.024, 0.026),
            COLORIS[6 + i % 2],
            FRUIT,
            7,
            3,
        )
    m.couronne(0, 1.532, 0, 0.041, 0.812, BRONZE, LAITON, 11)
    m.poutre((-0.081, 1.896, 0), (0.661, 1.896, 0.194), 0.081, BRONZE, LAITON)
    m.couronne(0.638, 2.038, 0.187, 0.041, 0.354, OR, LAITON, 11)
    m.boule((0.638, 2.127, 0.187), (0.093, 0.116, 0.093), CHENE, BOIS, 11, 8)


def tiroirs(m):
    m.taille_douce((0, 1.222, 0.0), (2.581, 2.437, 0.718), NOYER, BOIS)
    for y in (0.127, 1.289, 2.454):
        m.taille_douce((0, y, 0.0), (2.669, 0.114, 0.844), CHENE, BOIS)
        m.bloc((0, y, 0.429), (2.578, 0.019, 0.016), OR, LAITON)
    for i in range(5):
        for j in range(6):
            with m.repere((i - 2) * 0.49, 0.332 + j * 0.343 + (j // 3) * 0.131, 0.377):
                t = "803824" if (i + j) % 3 else VERDE
                m.taille_douce((0, 0, 0), (0.459, 0.309, 0.09), t, BOIS, k=2, coupe=0.029)
                m.taille_douce((0, 0.066, 0.059), (0.231, 0.078, 0.042), BRONZE, LAITON)
                m.bloc((0, 0.066, 0.08), (0.191, 0.054, 0.014), "deb57e", ÉTOFFE)
                m.disque(0, -0.061, 0.069, 0.051, OR, LAITON, 8, 0.061)
                cercle(m, (0, -0.086, 0.113), 0.043, 0.009, BRONZE, LAITON, 11, pans=4)
