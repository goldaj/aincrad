"""Petits ateliers du plateau. Les outils restent sur les tréteaux et les postes sont inactifs."""

from math import cos, sin, tau
from maillage import BOIS, FER, LAITON, ÉTOFFE, GRÈS, FEU, BLOC, TRONC, melange
from mobilier_interieur import CHENE, NOYER, OR, BRONZE, rang
from profils import tour, cercle

SUIT = "302827"
FERME = "3c3a3b"
FROID = "677a83"
CLAIR = "b3c4c9"


def tas(m):
    """Billot cerclé et petite enclume en acier, brunie à la base."""
    tour(
        m,
        (0, 0, 0),
        [(0, 0.387), (0.044, 0.412), (0.195, 0.391), (0.448, 0.373), (0.549, 0.378), (0.581, 0.363)],
        "714122",
        TRONC,
        16,
        boucher=True,
        nuance=0.19,
    )
    for h in (0.113, 0.429):
        r = 0.417 - 0.054 * h
        tour(m, (0, h, 0), [(0.0, r), (0.063, r)], FERME, FER, 18)
        for k in range(10):
            a = k * tau / 10
            m.boule((r * cos(a), h + 0.037, r * sin(a)), (0.021,) * 3, BRONZE, LAITON, 7, 3)
    for h, w, d, c in (
        (0.629, 0.447, 0.362, FERME),
        (0.703, 0.356, 0.277, "373b3e"),
        (0.811, 0.284, 0.226, "424c52"),
        (0.944, 0.464, 0.237, FROID),
        (0.992, 0.616, 0.241, CLAIR),
    ):
        m.taille_douce((-0.027, h, 0), (w, 0.132 if h < 0.99 else 0.055, d), c, FER, coupe=0.023)
    m.fut((-0.246, 0.925, 0), (-0.662, 1.005, 0), 0.119, 0.008, FROID, FER, 13)
    for s in (-1, 1):
        m.poutre((s * 0.127 - 0.033, 0.773, 0), (s * 0.227 - 0.031, 0.937, 0), 0.087, FERME, FER, largeur=0.212)
    m.bloc((0.207, 1.021, -0.021), (0.041, 0.006, 0.045), SUIT, FER)
    for j in range(5):
        a = j * 1.711
        m.bloc((0.176 * cos(a), 1.023, 0.047 * sin(a)), (0.032, 0.009, 0.019), "453e3c", FER)


def marteau(m):
    m.fut((-0.364, 0.042, 0), (0.143, 0.064, 0), 0.023, 0.031, CHENE, BOIS, 10)
    m.taille_douce((0.084, 0.067, 0.0), (0.121, 0.126, 0.237), FERME, FER, k=2, coupe=0.016)
    m.bloc((0.083, 0.066, 0.132), (0.115, 0.114, 0.036), FROID, FER)
    m.bloc((0.083, 0.067, -0.141), (0.061, 0.083, 0.061), FROID, FER)
    m.fut((-0.349, 0.042, 0), (-0.117, 0.054, 0), 0.034, 0.029, "774827", BOIS, 9)
    for i in range(5):
        m.fut(
            (-0.346 + 0.043 * i, 0.044 + 0.002 * i, 0),
            (-0.337 + 0.043 * i, 0.044 + 0.002 * i, 0),
            0.036,
            0.036,
            BRONZE,
            LAITON,
            10,
        )


def pinces(m):
    for k in (-1, 1):
        m.courbe(
            [
                (-0.397, 0.033, 0.071 * k),
                (-0.211, 0.031, 0.052 * k),
                (0, 0.047 + 0.012 * k, 0.0),
                (0.091, 0.027, -0.044 * k),
                (0.151, 0.027, -0.016 * k),
            ],
            0.012,
            FERME,
            FER,
            6,
        )
    m.couronne(0, 0.044, 0, 0.026, 0.067, BRONZE, LAITON, 10)


def meule(m):
    """Pierre verticale, manivelle et courroie sur une chèvre en bois."""
    for s in (-1, 1):
        for v in (-1, 1):
            m.poutre((0.517 * s, 0.047, 0.353 * v), (0.137 * s, 0.926, 0.225 * v), 0.119, CHENE)
        m.bloc((0, 0.439, 0.323 * s), (1.113, 0.159, 0.119), NOYER, BOIS)
        m.bloc((0.404 * s, 0.182, 0.0), (0.116, 0.127, 0.757), NOYER, BOIS)
        m.disque(0.399 * s, 0.447, 0.388, 0.058, BRONZE, LAITON, 9, 0.069)
    m.disque(0, 0.933, 0, 0.44, "81766b", GRÈS, 42, 0.299)
    m.disque(0, 0.933, 0, 0.373, "a59478", GRÈS, 42, 0.314)
    cercle(m, (0, 0.933, 0.157), 0.36, 0.009, "cdb995", GRÈS, 42)
    m.disque(0, 0.933, 0, 0.153, FERME, FER, 18, 0.433)
    m.fut((0, 0.933, -0.409), (0, 0.933, 0.443), 0.061, 0.069, FROID, FER, 12)
    m.poutre((0, 0.933, 0.399), (0.217, 0.824, 0.399), 0.069, BRONZE, LAITON)
    m.fut((0.214, 0.829, 0.372), (0.214, 0.829, 0.612), 0.034, 0.044, CHENE, BOIS, 9)


def soufflet(m):
    """Soufflet de cuir posé sur les quatre tenons d'un chevalet."""
    for x in (-0.406, 0.406):
        for s in (-1, 1):
            m.bloc((x, 0.724, 0.347 * s), (0.093, 1.456, 0.117), NOYER, BOIS)
            m.bloc((x, 1.29, 0.347 * s), (0.132, 0.073, 0.131), BRONZE, LAITON)
        m.bloc((x, 1.145, 0.0), (0.114, 0.129, 0.842), CHENE, BOIS)
    m.fut((-0.495, 1.349, 0), (-0.959, 1.275, 0), 0.096, 0.037, FROID, FER, 12)
    m.poutre((-0.572, 1.221, 0.0), (0.881, 1.221, 0.0), 0.065, CHENE)
    m.poutre((-0.576, 1.431, 0.0), (0.883, 1.925, 0.0), 0.074, CHENE)
    for i in range(24):

        def p(j, k):
            a = j * tau / 24
            r = 0.951 + 0.065 * (-1) ** k
            x = 0.613 * cos(a) * r
            return x, 1.226 + k * (0.427 + 0.296 * x) * 0.125, sin(a) * (0.241 + 0.103 * x) * r

        for k in range(8):
            m.face([p(i, k), p(i + 1, k), p(i + 1, k + 1), p(i, k + 1)], "894429" if k % 2 else "542d25", ÉTOFFE)
        for k in (0, 8):
            m.face([p(i, k), p(i + 1, k), (0, 1.226 + 0.427 * k / 8, 0)], NOYER, BOIS)
            m.boule(p(i, k), (0.017, 0.017, 0.017), BRONZE, LAITON, 5, 3)


def foyer_forge(m, haut):
    """Foyer en briques et hotte de tôle. Le bord arrière est à z = 0."""
    m.taille_douce((0, 0.104, 0.793), (3.76, 0.204, 1.773), "645142", GRÈS, coupe=0.115)
    m.bloc((0, 0.489, 0.651), (3.146, 0.613, 1.304), "78513e", BLOC)
    m.taille_douce((0, 0.821, 0.768), (3.489, 0.186, 1.594), "4c3a34", GRÈS, coupe=0.081)
    for j in range(7):
        for i in range(3):
            m.bloc(
                ((i - 1) * 0.988, 1.011 + 0.19 * j, 0.114),
                (0.981, 0.185, 0.217),
                melange("672c24", 0.77 + 0.314 * cos(i - j)),
                BLOC,
            )
    # Braises et volutes réchauffent les parements et les outils à côté du foyer.
    for k in range(93):
        r = 0.686 * ((k + 0.213) / 93) ** 0.524
        t = k * 2.39
        p = (
            cos(t) * r * 1.57,
            0.925 + 0.105 * (1.0 - r) + m.r.uniform(-0.041, 0.033),
            0.843 + r * sin(t) * 0.781,
        )
        flamme = sin(k * 0.164) > 0.087 and r < 0.633
        m.boule(
            p,
            (0.132, 0.083, 0.093),
            m.r.choice(("ff871e", "fa3716", "ffd768")) if flamme else m.r.choice(("752315", "421f15", "2f1e1b")),
            FEU if flamme else FER,
            6,
            3,
        )
    for j in range(32):
        x, z = m.r.uniform(-0.857, 0.832), m.r.uniform(0.512, 1.165)
        h = m.r.uniform(0.084, 0.395) * (0.492 + 0.624 * (1.0 - abs(x)))
        t = m.r.uniform(0, tau)
        points = []
        for k in range(8):
            v = k / 7
            points.append((x + 0.073 * sin(t + v * 5.31) * v, 1.012 + v * h, z + 0.071 * cos(t + v * 4.68) * v))
        m.courbe(
            points,
            [0.088, 0.092, 0.063, 0.049, 0.043, 0.027, 0.014, 0.003],
            m.r.choice(("ff691c", "ed430e", "ff9d1a", "ffbd2a")),
            FEU,
            7,
        )
    for k in range(29):
        x, z = m.r.uniform(-0.849, 0.838), m.r.uniform(0.643, 1.071)
        m.boule((x, m.r.uniform(1.639, 1.794), z), (0.006, 0.019, 0.006), "ffb22b", FEU, 4, 3)
    for s in (-1, 1):
        for j in range(7):
            m.bloc(
                (s * 1.417, 0.979 + j * 0.187, 0.661),
                (0.319, 0.182, 1.318),
                melange("9e4b38", 0.826 + 0.271 * sin(j * s)),
                BLOC,
            )
        m.poutre((s * 1.507, 2.166, 0.35), (s * 0.71, haut, 0.13), 0.082, FERME, FER)
    for a, b in ((1.541, 2.218), (0.708, haut)):
        m.bloc((0, b - 0.077, a * 0.484), (a * 2.277, 0.112, a * 1.053), FERME, FER)
    for i in range(16):

        def section(k, f):
            x = k / 8.0 - 1.0
            return x * (1.696 - 1.026 * f), 2.231 + f * (haut - 2.231), 1.543 - 0.876 * f

        a, b, c, u = section(i, 0), section(i + 1, 0), section(i + 1, 1), section(i, 1)
        m.face([a, b, c, u], melange("3a4143", 0.847 + 0.245 * sin(i * 1.71)), FER)
        if i % 2 == 0:
            rang(m, a, u, 0.023, BRONZE, LAITON, 6)
        m.disque((a[0] + b[0]) * 0.5, 2.186, 1.572, 0.031, OR, LAITON, 7, 0.055)
    for i in (0, 16):
        p, q = section(i, 0), section(i, 1)
        m.face([p, q, (q[0], q[1], 0), (p[0], p[1], 0)], FERME, FER)
        rang(m, p, q, 0.037, BRONZE, LAITON, 7)
    for v in (0.0, 0.144):
        m.bloc((0, 2.098 + v, 1.559), (3.494, 0.052, 0.045), BRONZE, LAITON)
    with m.repere(-1.178, 0.924, 1.373, 0.0):
        pinces(m)
