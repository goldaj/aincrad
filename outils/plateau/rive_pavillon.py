"""Galerie au bord du lac. Le point (0,0,0) est au pied de la grille du monte-charge."""

from math import sin, cos, pi, tau
from random import Random

from charpente_logis import lanterne
from maillage import BOIS, FER, LAITON, ÉMAIL, ÉTOFFE, LAMPE, LIMBE, PETALE, melange
from mobilier_interieur import CHENE, NOYER, OR, BRONZE
from profils import cercle, tour, lame_pliee
from marqueterie_lac import carrelage, NACRE, MIEL, JADE, EAU, ENCRE, LAGON

X = -18.213
Z = 7.968
DEMI = 1.162
CAGE = 2.383
CUIR = "824333"
BLEU = "266577"
ACIER = "38434d"
VERT = "62834d"


def cadran(m, r, *, a=0.567, couleur=ENCRE):
    """Petit indicateur entre les deux vantaux. Face +z."""
    m.disque(0, 0, 0.015, r, couleur, ÉMAIL, 39, 0.047)
    cercle(m, (0, 0, 0.044), r, 0.044 * r, OR, LAITON, 43)
    cercle(m, (0, 0, 0.045), r * 0.884, 0.022 * r, BRONZE, LAITON, 39)
    for k in range(24):
        t = tau * k / 24
        l = 0.543 if k % 6 == 0 else 0.669 if k % 3 == 0 else 0.786
        m.poutre(
            (r * l * sin(t), r * l * cos(t), 0.056),
            (r * 0.841 * sin(t), r * 0.841 * cos(t), 0.056),
            r * (0.062 if k % 6 == 0 else 0.034),
            NACRE,
            ÉMAIL,
        )
    for k, w in ((a, 0.781), (a + 2.271, 0.56)):
        m.poutre(
            (-0.19 * r * sin(k), -0.19 * r * cos(k), 0.073),
            (r * w * sin(k), r * w * cos(k), 0.073),
            r * 0.084,
            MIEL,
            LAITON,
        )
    m.disque(0, 0, 0.091, 0.149 * r, OR, LAITON, 11, 0.05)
    m.disque(0, 0, 0.129, 0.072 * r, NACRE, LAMPE, 13, 0.033)


def battants(m, *, ouvert=False):
    for k in (-1, 1):
        with m.repere(k * (0.459 if not ouvert else 0.931), 0, 0.0):
            w = 0.875 if not ouvert else 0.293
            for y, h, ton in ((0.415, 0.785, CHENE), (2.493, 0.394, NOYER)):
                m.taille_douce((0, y, 0), (w, h, 0.142), ton, BOIS, coupe=0.048)
                m.taille_douce((0, y, 0.077), (w - 0.122, h - 0.087, 0.061), BLEU, BOIS, coupe=0.032)
                for t in (-1, 1):
                    m.bloc((t * (w * 0.5 - 0.071), y, 0.117), (0.023, h - 0.181, 0.027), BRONZE, LAITON)
                    m.bloc((0, y + t * (h * 0.5 - 0.091), 0.118), (w - 0.119, 0.019, 0.027), OR, LAITON)
                    if not ouvert:
                        m.disque(0.324 * t, y, 0.148, 0.029, BRONZE, LAITON, 12, 0.028)
                if not ouvert:
                    m.disque(0, y, 0.131, 0.126 if y < 1 else 0.088, OR, LAITON, 4, 0.041)
                    m.disque(0, y, 0.157, 0.081 if y < 1 else 0.057, JADE, ÉMAIL, 4, 0.039)
            for s in (-1, 1):
                m.bloc(((w * 0.5 - 0.029) * s, 1.396, 0), (0.068, 2.733, 0.18), NOYER, BOIS)
                m.bloc(((w * 0.5 - 0.028) * s, 1.383, 0.097), (0.013, 2.674, 0.031), OR, LAITON)
            for i in range(6):
                u = (i - 2.5) * (w - 0.057) / 6
                v = w / 6
                for j in range(3):
                    y = 0.776 + j * 0.51
                    for a in (-1, 1):
                        m.fut(
                            (u - a * v * 0.467, y, a * 0.014),
                            (u + a * v * 0.467, y + 0.524, a * 0.014),
                            0.018,
                            0.016,
                            BRONZE,
                            LAITON,
                            6,
                        )
                    m.disque(u, y + 0.257, 0.026, 0.031 if not ouvert else 0.017, OR, LAITON, 8, 0.014)
            for v in (0.783, 2.314):
                m.bloc((0, v, 0), (w, 0.062, 0.197), OR, LAITON)
            if not ouvert:
                m.bloc((-k * 0.34, 1.251, 0.102), (0.103, 0.322, 0.063), BRONZE, LAITON)
                cercle(m, (-k * 0.34, 1.249, 0.175), 0.09, 0.017, OR, LAITON, 21)
    for s in (-1, 1):
        m.couronne(0.994 * s, 1.393, 0, 0.101, 2.803, ACIER, FER, 16)
        for t in (0.154, 0.271, 1.977, 2.644, 2.732):
            m.couronne(0.994 * s, t, 0.0, 0.133, 0.071, BRONZE, LAITON, 14)
            m.couronne(0.994 * s, t + 0.014, 0.0, 0.138, 0.014, OR, LAITON, 15)
    for y, h, e, ton in (
        (0.041, 0.082, 0.34, BRONZE),
        (2.727, 0.122, 0.292, NOYER),
        (2.935, 0.311, 0.262, BLEU),
        (3.139, 0.123, 0.381, NOYER),
    ):
        m.taille_douce((0, y, 0), (2.282, h, e), ton, LAITON if ton == BRONZE else BOIS, coupe=0.043)
    for s in (-1, 1):
        for j in range(4):
            u = (0.483 + 0.144 * j) * s
            m.disque(u, 2.933, 0.144, 0.078 - j * 0.009, OR, LAITON, 4, 0.052)
        m.fut((0.932 * s, 2.433, 0.061), (0.491 * s, 2.814, 0.028), 0.036, 0.041, BRONZE, LAITON, 7)
    with m.repere(0, 2.967, 0.196):
        cadran(m, 0.358)


def grille(m, l, *, paroi=False):
    for y, h, c in (
        (0.179, 0.341, NOYER),
        (0.491, 0.286, BLEU),
        (0.699, 0.089, BRONZE),
        (2.65, 0.161, NOYER),
        (3.08, 0.24, BLEU),
    ):
        m.bloc((0, y, 0), (l, h, 0.08), c, BOIS if c != BRONZE else LAITON)
    for y in (0.062, 0.653, 2.583, 2.946, 3.187):
        m.bloc((0, y, 0.051), (l, 0.042, 0.085), OR, LAITON)
    n = 10 if paroi else 12
    for i in range(n):
        xx = l * ((i + 0.5) / n - 0.5)
        m.bloc((xx, 1.647, 0), (0.032, 1.956, 0.038), ACIER, FER)
        m.boule((xx, 2.351, 0), (0.049, 0.073, 0.049), MIEL, LAITON, 8, 4)
        if i % 2 == 0:
            with m.repere(xx + l * 0.5 / n, 1.421, 0.032):
                for k in (-1, 1):
                    m.courbe(
                        [(0, -0.441, 0), (k * 0.159, -0.173, 0), (k * 0.136, 0.114, 0), (0, 0.364, 0)],
                        0.017,
                        BRONZE,
                        LAITON,
                    )
                m.disque(0, 0, 0.013, 0.081, OR, LAITON, 4, 0.03)
                m.disque(0, 0, 0.038, 0.053, JADE, ÉMAIL, 4, 0.042)


def monte_charge(m, a):
    a.bloc((0, 3.517, -CAGE * 0.5), (2 * DEMI, 7.143, CAGE), NOYER)
    m.bloc((0, 0.062, -CAGE * 0.5), (2 * DEMI, 0.132, CAGE), NOYER, BOIS)
    m.bloc((0, 3.248, -CAGE * 0.5), (2 * DEMI, 0.162, CAGE), NOYER, BOIS)
    with m.repere(0, 0, -0.081):
        battants(m)
    with m.repere(0, 0, -CAGE + 0.077, pi):
        grille(m, 2 * DEMI, paroi=True)
    for s in (-1, 1):
        with m.repere(s * (DEMI - 0.041), 0, -CAGE * 0.5, s * -pi * 0.5):
            grille(m, CAGE)
        for k in (-1, 1):
            u, v = s * (DEMI - 0.061), -CAGE * 0.5 + k * (CAGE * 0.5 - 0.106)
            m.couronne(u, 3.642, v, 0.085, 7.366, ACIER, FER, 11)
            for y in (0.107, 0.817, 2.741, 3.221, 5.711, 6.998):
                m.couronne(u, y, v, 0.121, 0.133, BRONZE, LAITON, 12)
                m.couronne(u, y + 0.013, v, 0.132, 0.029, MIEL, LAITON, 12)
            m.bloc((s * (DEMI - 0.14), 3.577, v), (0.071, 7.171, 0.092), BRONZE, LAITON)
        for y in (3.321, 5.636, 7.038):
            m.bloc((0, y, -CAGE * 0.5 + s * (CAGE * 0.5 - 0.084)), (2 * DEMI, 0.108, 0.107), NOYER, BOIS)
            m.bloc(((DEMI - 0.083) * s, y, -CAGE * 0.5), (0.114, 0.112, CAGE), NOYER, BOIS)
        for u in (-1, 1):
            for h, t in ((3.34, 5.618), (5.672, 7.042)):
                v = -CAGE * 0.5
                m.poutre(
                    (s * (DEMI - 0.057), h, v + u * 1.097),
                    (s * (DEMI - 0.057), t, v - u * 1.097),
                    0.053,
                    BRONZE,
                    LAITON,
                )
        with m.repere(0.64 * s, 6.462, -CAGE * 0.55):
            for z in (-0.109, 0.109):
                cercle(m, (0, 0, z), 0.412, 0.041, BRONZE, LAITON, 36)
                for k in range(10):
                    t = tau * k / 10
                    m.poutre((0, 0, z), (0.397 * sin(t), 0.397 * cos(t), z), 0.038, OR, LAITON)
            m.disque(0, 0, 0, 0.113, ENCRE, FER, 12, 0.362)
            m.courbe(
                [(-0.416, -3.189, 0)]
                + [(0.416 * -cos(k * pi / 16), 0.416 * sin(k * pi / 16), 0) for k in range(17)]
                + [(0.416, -1.784, 0)],
                0.034,
                CUIR,
                BOIS,
                10,
            )
            m.couronne(0.416, -2.208, 0, 0.113, 0.898, ACIER, FER, 16)
            for y in (-2.544, -1.864):
                m.couronne(0.416, y, 0, 0.122, 0.096, BRONZE, LAITON, 16)
    m.fut((-1.09, 6.452, -CAGE * 0.72), (1.091, 6.452, -CAGE * 0.72), 0.074, 0.074, ACIER, FER, 11)
    for x in (-0.64, 0.64):
        m.fut((x, 6.456, -CAGE * 0.721), (x, 6.456, -CAGE * 0.481), 0.059, 0.063, BRONZE, LAITON, 11)
        m.bloc(
            ((DEMI - 0.066) * (1 if x > 0 else -1), 6.448, -CAGE * 0.5), (0.081, 0.126, CAGE - 0.119), ACIER, FER
        )
    with m.repere(0, 3.171, -CAGE * 0.442):
        lanterne(m, 0.52, 0.153, teinte="fce1a3")


def rinceau(m, j):
    """Le ruban repose sur le cintre. Les perles pendent au-dessus des passants."""
    ton = (LAGON, BLEU, JADE, EAU)[j % 4]

    def p(i, v):
        t = i / 28.0
        w = 0.496 - 0.194 * sin(t * pi)
        q = (sin(t * pi)) ** 0.645
        return (
            -3.308 + 6.616 * t,
            4.989 + 1.236 * q - v * w,
            0.276 + 0.046 * v + (0.048 + 0.011 * v) * sin(t * pi * 21),
        )

    for i in range(28):
        for v1, v2, c, mat in (
            (0.0, 0.084, OR, LAITON),
            (0.084, 0.851, ton, ÉTOFFE),
            (0.851, 0.906, NACRE, ÉTOFFE),
            (0.906, 1.0, MIEL, ÉTOFFE),
        ):
            m.face([p(i, v1), p(i, v2), p(i + 1, v2), p(i + 1, v1)], c, mat)
        if i % 2 == 0:
            x, y, z = p(i + 1, 0.32)
            m.disque(x, y - 0.031, z + 0.036, 0.055, OR, LAITON, 4, 0.019)
        if i in (0, 5, 11, 17, 23, 27):
            x, y, z = p(i, 0)
            m.poutre((x, y - 0.091, z), (x, 6.937, z - 0.141), 0.034, BRONZE, LAITON)
        if i % 2 == 1:
            x, y, z = p(i, 1)
            h = 0.117 + 0.194 * (1 + cos(6 * pi * i / 28)) * 0.5
            m.fut((x, y, z), (x, y - h, z), 0.009, 0.008, OR, LAITON, 6)
            m.boule((x, y - h - 0.049, z), (0.041, 0.085, 0.043), NACRE if i % 4 == 1 else JADE, ÉMAIL, 7, 4)


def feuillage(m, j):
    g = Random(819 + j)
    # Panier accroché à la couronne haute du fût.
    ton = ("abcbe4", "faf3d8", "e7a693", "efc0c6")[j % 4]
    tour(
        m,
        (0, 3.019, 0),
        [(0, 0.464), (0.13, 0.5), (0.345, 0.683), (0.464, 0.697), (0.51, 0.68), (0.51, 0.574), (0.318, 0.467)],
        BLEU,
        ÉMAIL,
        24,
    )
    for y, r, t in ((3.055, 0.474, 0.026), (3.386, 0.689, 0.015), (3.499, 0.695, 0.026)):
        cercle(m, (0, y, 0), r, t, OR, LAITON, 29, frontal=False)
    for i in range(28):
        a = tau * i / 28
        with m.repere(a=a):
            m.poutre((0, 3.048, 0.476), (0, 3.488, 0.708), 0.023, BRONZE, LAITON)
            x = g.uniform(0.717, 0.887)
            q = g.uniform(3.21, 3.773)
            for s in (-1, 1):
                u = g.uniform(-0.083, 0.076)
                l = g.uniform(0.061, 0.131) * s
                sommet = (u, 3.668, 0.636)
                bord = (u + l, 3.634, 0.659)
                v = (u + 0.021, q, x)
                m.face([(0, 3.447, 0.548), sommet, bord], VERT, LIMBE)
                m.face([sommet, v, bord], melange(VERT, g.uniform(0.817, 1.67)), LIMBE)
            if i % 2:
                p = (0, 3.513, 0.597)
                for k in range(5):
                    w = (0.064 * sin(k * 2.39), 3.493 - 0.128 * k, 0.713 + 0.076 * sin(k * 1.728))
                    m.fut(p, w, 0.017, 0.007, "45592d", LIMBE, 5)
                    for s in (-1, 1):
                        lame_pliee(
                            m,
                            p,
                            w,
                            (w[0] + s * 0.08, w[1] + 0.081, w[2] + 0.051),
                            (w[0], w[1] + 0.035, w[2] - 0.047),
                            melange(VERT, 1.249),
                            LIMBE,
                            s,
                        )
                    p = w
            if i % 3 != 1:
                for k in range(5):
                    a = tau * k / 5
                    o = (0.011, 3.615, 0.732)
                    v = (0.123 * cos(a), 3.615 + 0.129 * sin(a), 0.816)
                    for s in (-1, 1):
                        m.face(
                            [o, (0.102 * cos(a + s * 0.572), 3.615 + 0.111 * sin(a + s * 0.572), 0.776), v],
                            melange(ton, 1.0 + 0.117 * s),
                            PETALE,
                        )
                m.boule((0, 3.615, 0.757), (0.047, 0.048, 0.045), MIEL, ÉMAIL, 7, 4)


def bagues(m, j):
    for y, r, h, c in (
        (0.514, 0.487, 0.061, OR),
        (0.714, 0.477, 0.279, BLEU),
        (0.874, 0.486, 0.072, BRONZE),
        (0.948, 0.469, 0.027, OR),
        (1.142, 0.472, 0.02, OR),
        (2.994, 0.465, 0.081, BRONZE),
    ):
        m.couronne(0, y, 0, r, h, c, LAITON if c != BLEU else ÉMAIL, 28)
    for i in range(12):
        with m.repere(a=i * tau / 12):
            m.disque(0, 0.723, 0.474, 0.086, NACRE, ÉMAIL, 4, 0.017)
            m.disque(0, 0.723, 0.489, 0.048, MIEL, LAITON, 4, 0.021)
    feuillage(m, j)


def cette_rive(m):
    # Le chemin et sa traversée perpendiculaire restent au sol, sans ressaut physique.
    for s in (-1, 1):
        for j in range(5):
            x = -16 + j * 8
            with m.repere(x, 0, s * 8):
                bagues(m, j + s)
            if j < 4:
                with m.repere(x + 4, 0, s * 8, 0 if s == 1 else pi):
                    rinceau(m, j)
        for t in (0.0, 0.163):
            v = 5.781 + t
            m.bloc(
                (0, 0.027, s * v),
                (34.31, 0.024, 0.054 if t else 0.142),
                BRONZE if t else BLEU,
                LAITON if t else ÉMAIL,
            )
        for j in range(27):
            m.bloc(((j - 13) * 1.269, 0.032, s * 5.783), (0.487, 0.019, 0.069), MIEL, LAITON)
        carrelage(m, (s * 11.981, 0.0, 0), 2.865, h=0.025, unique=s)
    carrelage(m, (0.0, 0.0, 0), 5.146, h=0.028)


def pavillon(m, appuis):
    monte_charge(m, appuis)
    with m.repere(-X, 0.01, -Z):
        cette_rive(m)
