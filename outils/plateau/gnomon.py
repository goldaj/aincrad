"""Objets de précision de la rue du cadran. Les anneaux tournent autour du point de support."""

from math import cos, sin, pi, tau
from maillage import BOIS, LAITON, ÉMAIL, LAMPE
from mobilier_interieur import NOYER, CHENE, OR, BRONZE, rang
from orfevrerie_logis import astre, croissant
from profils import tour, cercle
from rouages import IRIS, MINUIT, ECUME, cadrature, aiguilles, roue


def anneau(m, r, k, ton, nb=36, *, astre=False):
    """Incliner un anneau par rapport au plan horizontal et garder les bouts du mouvement sur l'axe."""

    def p(i, s, h):
        a = tau * i / nb
        return s * sin(a), h * cos(k) + s * cos(a) * sin(k), s * cos(a) * cos(k) - h * sin(k)

    for i in range(nb):
        for u, w in ((-1, 1), (1, -1)):
            a = r + u * 0.026 * r
            b = r + w * 0.026 * r
            v = 0.027 * r * u
            m.face([p(i, a, v), p(i + 1, a, v), p(i + 1, b, v), p(i, b, v)], ton, LAITON)
            m.face([p(i, a, v), p(i, a, -v), p(i + 1, a, -v), p(i + 1, a, v)], ton, LAITON)
        if i % 3 == 0:
            rang(m, p(i, r * 0.946, -0.009), p(i, r * 1.039, -0.009), 0.013 * r, ECUME, LAITON, 6)
    if astre:
        for i in (0, nb // 2):
            m.boule(p(i, r, 0), (0.099 * r, 0.099 * r, 0.099 * r), "96dfd9" if not i else "efb85a", ÉMAIL, 17, 9)
            rang(m, p(i, r * 0.31, 0), p(i, r * 0.918, 0), 0.011 * r, OR, LAITON, 7)
    for i in (nb // 4, nb * 3 // 4):
        m.boule(p(i, r, 0), (0.059 * r, 0.059 * r, 0.059 * r), OR, LAITON, 10, 5)


def planetes(m):
    # Bras de longueurs distinctes dans trois plans, à l'intérieur du rail d'équateur.
    anneau(m, 0.839, 0.887, OR, 44, astre=True)
    anneau(m, 1.022, -0.602, BRONZE, 48)
    rang(m, (-1.033, 0, 0), (1.033, 0, 0), 0.017, OR, LAITON, 9)
    for i, t in enumerate((0.33, 1.371, 3.682, 4.987)):
        x, z = 1.177 * sin(t), 1.177 * cos(t)
        y = 0.146 + 0.282 * cos(t * 2.0)
        rang(m, (0, 0, 0), (x, y, z), 0.013, BRONZE, LAITON, 7)
        r = (0.111, 0.128, 0.097, 0.117)[i]
        m.boule((x, y, z), (r, r, r), ("73baba", "edc480", "b94b32", "f8eaca")[i], ÉMAIL, 17, 9)
        if i == 1:
            cercle(m, (x, y, z), r * 1.517, 0.014, OR, n=22, frontal=False)


def etoile(m):
    m.boule((0, 0, 0), (0.336, 0.336, 0.336), "cd8236", LAMPE, 30, 16)
    for i in range(12):
        with m.repere(a=tau * i / 12):
            m.courbe(
                [(0.0, -0.343, 0), (0.0, -0.262, 0.241), (0.0, 0, 0.341), (0.0, 0.262, 0.241), (0.0, 0.343, 0)],
                0.017,
                OR,
                LAITON,
                6,
                lisser=True,
            )


def tellurium(d, x, y, z):
    m = d.lot("Soleil", "Orfèvrerie")
    with m.repere(x, y, z):
        tour(
            m,
            (0, 0, 0),
            [
                (0, 1.41),
                (0.086, 1.418),
                (0.118, 1.309),
                (0.19, 1.291),
                (0.249, 1.153),
                (0.301, 0.821),
                (0.392, 0.741),
                (0.457, 0.542),
                (0.701, 0.357),
                (0.868, 0.246),
                (0.969, 0.109),
                (1.663, 0.053),
            ],
            NOYER,
            BOIS,
            48,
        )
        for v, r, e in (
            (0.09, 1.405, 0.018),
            (0.208, 1.269, 0.021),
            (0.312, 0.882, 0.042),
            (0.522, 0.497, 0.021),
            (0.742, 0.33, 0.041),
            (0.901, 0.206, 0.026),
        ):
            cercle(m, (0, v, 0), r, e, OR, n=44, frontal=False)
        for i in range(12):
            t = tau * i / 12
            with m.repere(sin(t) * 1.153, 0.275, cos(t) * 1.153, -t):
                m.couronne(0, 0.01, 0, 0.069, 0.037, BRONZE, LAITON, 11)
                m.boule((0, 0.042, 0), (0.04, 0.04, 0.04), ECUME if i % 3 == 0 else "388888", ÉMAIL, 9, 5)
        for s in (-1, 1):
            rang(m, (s * 0.562, 0.329, 0), (s * 1.477, 1.577, 0), 0.071, BRONZE, LAITON, 11)
            m.courbe(
                [(s * 0.67, 0.338, -0.021), (s * 1.429, 0.681, 0), (s * 1.51, 1.186, 0), (s * 1.514, 1.621, 0)],
                0.04,
                OR,
                LAITON,
                9,
                lisser=True,
            )
            m.boule((s * 1.497, 1.59, 0), (0.119, 0.141, 0.129), OR, LAITON, 13, 6)
        with m.repere(y=1.594):
            anneau(m, 1.468, 0.111, BRONZE, 60)
            anneau(m, 1.472, 0.951, OR, 60)
            anneau(m, 1.391, -0.686, IRIS, 60)
            rang(m, (-1.493, 0, 0), (-1.374, 0, 0), 0.041, OR, LAITON, 8)
            rang(m, (1.493, 0, 0), (1.374, 0, 0), 0.041, OR, LAITON, 8)
    for nom, rpm, fonction in (("Planetes", 87, planetes), ("Etoile", -141, etoile)):
        d.mouvement(nom, (x, y + 1.594, z), 0, (rpm, 0, 0, "y"), fonction)
    d.lumiere((x, y + 1.718, z + 0.161), "ffcf76", 4.611, 1.174, 0.323)
    d.pilier(x, z, 1.418, 2.432, y=y, n=24)


def ornement(m):
    """Garniture d'horloge haute pour un des deux montants."""
    tour(
        m,
        (0, 0, 0),
        [
            (0, 0.327),
            (0.26, 0.342),
            (0.44, 0.237),
            (0.53, 0.202),
            (1.043, 0.238),
            (1.547, 0.123),
            (3.277, 0.127),
            (3.614, 0.223),
            (3.915, 0.168),
            (5.926, 0.117),
            (6.388, 0.204),
            (6.871, 0.189),
        ],
        MINUIT,
        BOIS,
        16,
    )
    for y, r in (
        (0.267, 0.332),
        (0.483, 0.247),
        (1.046, 0.241),
        (1.297, 0.214),
        (3.467, 0.172),
        (3.716, 0.239),
        (4.437, 0.179),
        (6.194, 0.196),
    ):
        cercle(m, (0, y, 0), r, 0.037, OR, n=20, frontal=False)
    m.disque(0, 3.674, 0.254, 0.421, IRIS, ÉMAIL, 21, 0.118)
    cercle(m, (0, 3.674, 0.321), 0.396, 0.023, OR, n=21)
    with m.repere(0, 3.674, 0.337):
        croissant(m, 0.301)


def cadran_haut(d, z):
    x = 2.193
    y = 4.743
    m = d.lot("Cadran", "Orfèvrerie")
    with m.repere(z=z):
        for k in (-1, 1):
            d.serie("Quille", (x * k, 0, z), 0, ornement)
            d.pilier(x * k, z, 0.353, 5.992, n=11)
            m.poutre((k * x, 5.126, 0), (k * 0.331, 6.821, 0), 0.213, NOYER, BOIS)
            m.poutre((k * x, 5.496, 0.131), (k * 0.584, 6.861, 0.131), 0.079, OR, LAITON)
            m.poutre((k * x, 4.439, 0), (k * 1.226, 4.539, 0.011), 0.263, CHENE, BOIS)
            m.poutre((k * x, 1.061, 0), (k * 0.519, 3.377, 0.042), 0.121, BRONZE, LAITON)
            m.poutre((k * x, 1.689, 0), (k * 1.023, 3.568, 0.042), 0.066, OR, LAITON)
            for i in range(5):
                v = 2.692 + i * 0.447
                m.disque(k * (x + 0.021), v, 0.162, 0.083, BRONZE, LAITON, 8, 0.112)
        for v in (1.173, 2.616, 3.602, 4.817, 6.781):
            m.bloc((0, v, -0.182), (4.551, 0.123, 0.164), CHENE, BOIS)
        for i in range(13):
            u = (i - 6) * 0.279
            m.fut((u, 1.176, -0.137), (u, 3.778, -0.137), 0.026, 0.026, BRONZE, LAITON, 7)
            for v in (1.41, 2.253, 2.917):
                m.boule((u, v + 0.147 * cos(i * 0.77), -0.137), (0.06, 0.099, 0.063), OR, LAITON, 9, 5)
        with m.repere(0, y, 0.121):
            cadrature(m, 1.629, jour=True)
            cercle(m, (0, 0, -0.07), 1.813, 0.045, OR, n=69)
            for i in range(24):
                t = tau * i / 24.0
                m.disque(1.789 * sin(t), 1.789 * cos(t), -0.03, 0.077, OR if i % 3 else ECUME, LAITON, 4, 0.083)
            m.disque(0, 0, 0.237, 0.117, OR, LAITON, 20, 0.128)
        with m.repere(0, y, -0.132, pi):
            m.disque(0, 0, 0, 1.715, IRIS, ÉMAIL, 48, 0.129)
            for r in (0.711, 1.463, 1.689):
                cercle(m, (0, 0, 0.073), r, 0.037, OR, n=57)
            with m.repere(z=0.079):
                astre(m, 1.381, OR, n=12, e=0.056)
    aiguilles(d, "Astrolabe", (0, y, z + 0.121), 0, 1.629)
    d.mouvement("Satellite", (0, y, z - 0.321), pi, (-90, 0, 0, "z"), roue, 0.607, 32)
    d.bloc((0, 1.396, z - 0.127), (4.261, 2.827, 0.284))
    d.lumiere((-2.614, 5.812, z + 1.344), "ffe1aa", 4.992, 1.854)
