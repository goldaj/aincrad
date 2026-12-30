"""Fontaine-horloge de l'îlot. Architecture et horlogerie décoratives du premier plateau."""

from math import sin, cos, tau, pi, sqrt
from random import Random

from maillage import BOIS, ÉMAIL, LAITON, GRÈS, FER, CUIVRE, LAMPE, TERRE, FEU
from profils import cercle, tour
from mobilier_interieur import NOYER, CHENE, BRONZE, OR
from marqueterie_lac import ENCRE, EAU, MIEL, JADE, NACRE
from orfevrerie_logis import croissant, astre
from rouages import roue, repere, aiguille

AZIMUT = 0.508
RAYON = 2.633
CENTRE = 6.761
IVOIRE = "eeead4"
NYMPHE = "77ddd0"
ZINC = "455159"
ORANGE = "cb6351"
BLEU = "254972"
TURQUOISE = "28889d"


def eau(m, r, y):
    # Nappe à bord circulaire. Les deux cuves partagent le bruit des becs et de la chute.
    n = 72
    for i in range(n):

        def p(j):
            return (r * sin(tau * j / n), y, r * cos(tau * j / n))

        m.face([(0, y, 0), p(i), p(i + 1)], TURQUOISE, TERRE)


def jet(m, p, q, h, r, *, n=19):
    """Parabole. Au départ h est la flèche au-dessus de la cote du bec, en mètres."""
    x, y, z = p
    u, v, w = q
    if y <= v or h <= 0:
        raise ValueError("Chute impossible")
    a = sqrt(h) + sqrt(y - v + h)

    # g s'élimine dans le temps de vol réduit. Section resserrée quand le flux accélère.
    def point(t):
        return x + (u - x) * t, y + h - (a * t - sqrt(h)) ** 2, z + (w - z) * t

    pts = [point(i / n) for i in range(n + 1)]
    m.courbe(
        pts, [r * (1.0 + 3.81 * (i / n) ** 2) ** (-0.25) for i in range(n + 1)], "baf7ec", ÉMAIL, 11, lisser=True
    )


def ecume(m, p, r):
    x, y, z = p
    for i in range(19):
        t = tau * i / 19
        tache = r * (0.538 + 0.217 * cos(i * 67.51))
        h = r * (0.17 + 0.083 * cos(i * 41.09))
        m.boule(
            (x + tache * sin(t), y + h * 0.16, z + tache * cos(t)), (h * 1.29, h, h * 1.276), "f3fffb", FEU, 6, 3
        )
    for k in (0.945, 1.343):
        cercle(m, (x, y + 0.006, z), k * r, 0.012, "b3f2ef", FEU, 24, frontal=False, pans=4)


def pied(m):
    # Un dais renversé. Lèvre claire, ressauts de métal, retour réel dans la cuve.
    tour(
        m,
        (0, 0, 0),
        [
            (0.023, 3.349),
            (0.121, 3.334),
            (0.178, 3.276),
            (0.239, 3.181),
            (0.519, 3.202),
            (0.694, 3.333),
            (0.781, 3.363),
            (0.811, 3.391),
            (0.887, 3.372),
            (0.958, 3.352),
            (0.991, 3.273),
            (0.991, 3.153),
            (0.951, 3.096),
            (0.886, 3.091),
            (0.541, 2.978),
            (0.304, 2.921),
            (0.254, 2.772),
        ],
        IVOIRE,
        GRÈS,
        96,
    )
    tour(m, (0, 0, 0), [(0.246, 3.189), (0.538, 3.217), (0.648, 3.312)], EAU, ÉMAIL, 80)
    for y, r, t in (
        (0.127, 3.334, 0.031),
        (0.221, 3.231, 0.04),
        (0.637, 3.309, 0.047),
        (0.844, 3.379, 0.035),
        (0.963, 3.116, 0.025),
        (0.99, 3.283, 0.016),
    ):
        cercle(m, (0, y, 0), r, t, OR if t < 0.041 else BRONZE, LAITON, 88, frontal=False)
    m.couronne(0, 0.176, 0, 2.976, 0.181, "245579", ÉMAIL, 77)
    for i in range(48):
        with m.repere(a=tau * i / 48):
            m.disque(0, 0.456, 3.224, 0.117, OR, LAITON, 4, 0.046)
            m.disque(
                0, 0.456, 3.259, 0.076, NYMPHE if i % 4 == 0 else NACRE, LAMPE if i % 4 == 0 else ÉMAIL, 4, 0.042
            )
            m.boule((0, 0.851, 3.398), (0.032, 0.032, 0.031), BRONZE, LAITON, 9, 4)
            m.bloc((0, 0.273, 2.233), (0.113, 0.041, 1.538), "368f90" if i % 2 else BLEU, ÉMAIL)
    tour(
        m,
        (0, 0, 0),
        [
            (0.241, 0.967),
            (0.861, 1.026),
            (0.968, 0.911),
            (1.034, 0.829),
            (1.168, 0.804),
            (1.398, 0.623),
            (1.413, 0.547),
            (2.772, 0.497),
            (2.831, 0.703),
            (2.974, 0.713),
            (3.069, 0.636),
            (3.188, 1.014),
            (3.449, 1.298),
            (3.719, 1.437),
            (3.809, 1.438),
            (3.931, 1.366),
            (3.938, 1.262),
            (3.487, 1.01),
            (3.326, 0.681),
        ],
        TURQUOISE,
        ÉMAIL,
        62,
    )
    for h, r, e in (
        (0.907, 0.989, 0.07),
        (1.182, 0.831, 0.041),
        (1.403, 0.617, 0.041),
        (2.86, 0.693, 0.062),
        (3.349, 1.207, 0.065),
        (3.734, 1.431, 0.079),
        (3.889, 1.398, 0.034),
    ):
        cercle(m, (0, h, 0), r, e, OR, LAITON, 56, frontal=False)
    m.couronne(0, 3.277, 0, 0.737, 0.119, BRONZE, LAITON, 40)
    for i in range(24):
        with m.repere(a=tau * i / 24):
            m.courbe(
                [(0, 2.916, 0.621), (0, 3.057, 0.81), (0, 3.277, 1.158), (0, 3.594, 1.398), (0, 3.721, 1.432)],
                0.024,
                OR,
                LAITON,
                8,
            )
            m.disque(0, 3.56, 1.388, 0.068, NYMPHE, LAMPE, 4, 0.063)
            m.fut((0, 1.372, 0.611), (0, 2.87, 0.511), 0.042, 0.035, BRONZE, LAITON, 8)


def aubes(m):
    # Deux jantes, broches à tête frappée et godets de cuivre ouverts en amont.
    for s in (-1, 1):
        for r, t, ton in ((0.791, 0.048, OR), (1.082, 0.071, BRONZE), (1.169, 0.049, OR)):
            cercle(m, (0, 0, s * 0.179), r, t, ton, LAITON, 52)
    for i in range(16):
        t = tau * i / 16

        def p(u, v, z):
            return (sin(t) * v + cos(t) * u, cos(t) * v - sin(t) * u, z)

        if i % 2 == 0:
            for s in (-1, 1):
                m.poutre(p(0, 0.138, s * 0.132), p(0, 1.18, s * 0.187), 0.075, CHENE, BOIS)
        for s in (-1, 1):
            m.boule(p(0, 1.124, 0.195 * s), (0.047, 0.048, 0.048), OR, LAITON, 7, 4)
            m.poutre(p(0.021, 0.836, s * 0.118), p(0.113, 1.321, s * 0.118), 0.037, ZINC, FER)
        for du, dv in (((-0.012, 0.956), (-0.081, 1.161)), ((-0.081, 1.161), (0.067, 1.347))):
            a = p(*du, -0.154)
            b = p(*dv, -0.154)
            u = p(*du, 0.154)
            v = p(*dv, 0.154)
            m.face([a, b, v, u], "c27348", CUIVRE)
            m.fut(b, v, 0.029, 0.029, OR, LAITON, 7)
    for z, r, h, c in (
        (0, 0.264, 0.461, BRONZE),
        (0.244, 0.182, 0.075, OR),
        (0.298, 0.123, 0.048, EAU),
        (0.327, 0.077, 0.061, NYMPHE),
    ):
        m.disque(0, 0, z, r, c, LAMPE if c == NYMPHE else LAITON, 15, h)


def fontaine(m, e):
    eau(e, 3.105, 0.849)
    eau(e, 1.255, 3.849)
    # Sortie de la cuve, guidage du jet et impact sur le côté gauche de la roue.
    m.courbe(
        [(-0.469, 3.647, 1.032), (-0.591, 3.745, 1.334), (-0.731, 3.749, 1.596), (-0.801, 3.714, 1.852)],
        0.117,
        OR,
        LAITON,
        19,
    )
    jet(e, (-0.801, 3.744, 1.854), (-1.138, 2.692, 1.998), 0.023, 0.089)
    jet(e, (-1.138, 2.692, 1.998), (-1.273, 0.831, 1.964), 0.014, 0.055)
    ecume(e, (-1.263, 0.868, 1.953), 0.266)
    ecume(e, (0.06, 0.867, 2.013), 0.359)
    # Chevalet en Y, de part et d'autre du vilebrequin.
    for w in (1.728, 2.309):
        for s in (-1, 1):
            m.poutre((s * 0.698, 0.257, w), (0, 2.173, w), 0.115, NOYER, BOIS)
            m.poutre((s * 0.579, 0.601, w), (s * 0.058, 2.118, w), 0.031, OR, LAITON)
        m.disque(0, 2.108, w, 0.174, BRONZE, LAITON, 17, 0.084)
    m.disque(0, 2.108, 1.163, 0.095, OR, LAITON, 16, 2.582)
    for s in (-1, 1):
        for k in (-1, 1):
            p = (s * 0.79, 3.782, k * 0.881)
            q = (s * 1.019, 3.863, k * 1.138)
            m.fut(p, q, 0.096, 0.073, OR, LAITON, 13)
            arrivee = (s * 1.882, 0.825, k * 2.013)
            jet(e, q, arrivee, 0.028, 0.064)
            ecume(e, (arrivee[0], 0.865, arrivee[2]), 0.204)
        # Reprise du trop-plein depuis la tête des conduites.
        m.courbe(
            [
                (s * 2.679, 0.381, 0),
                (s * 2.689, 3.11, 0),
                (s * 2.204, 4.627, 0),
                (s * 1.249, 5.301, 0),
                (s * 0.693, 4.88, 0),
                (s * 0.61, 4.656, 0),
            ],
            0.098,
            "be7048",
            CUIVRE,
            14,
        )
        jet(e, (s * 0.61, 4.666, 0), (s * 0.411, 3.823, 0), 0.018, 0.068)
        ecume(e, (s * 0.417, 3.858, 0), 0.148)
        for k in (-1, 1):
            m.courbe(
                [(s * 2.551, 1.427, 0), (s * 2.533, 1.674, k * 0.518), (s * 2.387, 1.756, k * 0.756)],
                0.115,
                BRONZE,
                LAITON,
                13,
            )
            jet(e, (s * 2.388, 1.76, k * 0.756), (s * 2.113, 0.829, k * 1.658), 0.181, 0.065)
            ecume(e, (s * 2.113, 0.867, k * 1.653), 0.191)


def couronne(m):
    # La lunette est évidée pour laisser voir cinq roues à entraxe réel.
    r = RAYON
    tour(
        m,
        (0, 0, 0),
        [
            (-0.243, 1.687),
            (-0.222, r + 0.041),
            (-0.168, r + 0.196),
            (-0.061, r + 0.212),
            (0.024, r + 0.099),
            (0.028, 1.706),
            (-0.041, 1.663),
            (-0.243, 1.687),
        ],
        ENCRE,
        ÉMAIL,
        96,
        frontal=True,
    )
    for k, t, y, ton in (
        (1.046, 0.029, 0.026, BRONZE),
        (0.995, 0.019, 0.049, OR),
        (0.909, 0.009, 0.049, OR),
        (0.705, 0.011, 0.036, OR),
        (0.689, 0.007, 0.031, NACRE),
        (0.637, 0.021, 0.017, OR),
    ):
        cercle(m, (0, 0, y), r * k, r * t, ton, LAITON, 80, pans=9)
    for i in range(60):
        t = tau * i / 60
        s, c = sin(t), cos(t)
        if i % 5 == 0:
            repere(m, 0.807 * s * r, 0.807 * c * r, 0.079, t, i // 5, r, "ffeaad")
            m.disque(r * s * 0.951, r * c * 0.951, 0.069, 0.076, NYMPHE, LAMPE, 4, 0.059)
            m.disque(s * 1.737, c * 1.737, 0.046, 0.039, BRONZE, LAITON, 9, 0.072)
            if i % 15 == 0:
                u, v = s * (r + 0.303), c * (r + 0.303)
                m.disque(u, v, -0.081, 0.271, OR, LAITON, 16, 0.22)
                m.disque(u, v, 0.038, 0.227, EAU, ÉMAIL, 16, 0.123)
                with m.repere(u, v, 0.117):
                    astre(m, 0.217, MIEL, mat=LAMPE, n=8, e=0.064)
        else:
            m.poutre(
                (s * r * 0.964, c * r * 0.964, 0.071), (s * r * 0.931, c * r * 0.931, 0.071), 0.021, OR, LAITON
            )
        if i % 5 == 2:
            m.disque(s * (r + 0.22), c * (r + 0.22), -0.084, 0.112, BRONZE, LAITON, 12, 0.163)
            m.disque(s * (r + 0.22), c * (r + 0.22), 0.023, 0.072, NYMPHE, LAMPE, 9, 0.048)
    m.disque(0, 0, 0.316, 0.171, BRONZE, LAITON, 18, 0.143)
    m.disque(0, 0, 0.407, 0.115, OR, LAITON, 17, 0.061)
    m.boule((0, 0, 0.453), (0.083, 0.084, 0.085), NYMPHE, LAMPE, 14, 7)


def carte_du_ciel(m):
    g = Random(311)
    # La face étoilée est indépendante des affleurements du cadran avant.
    m.disque(0, 0, 0.0, 2.426, "112941", ÉMAIL, 80, 0.091)
    for h in (0.442, 1.537, 1.911, 2.19, 2.381):
        cercle(m, (0, 0, 0.063), h, 0.017 if h < 2.1 else 0.043, OR, LAITON, 64)
    for i in range(14):
        t = tau * i / 14
        points = []
        for k in range(4):
            a = t + 0.186 * sin(2.597 * k) + g.uniform(-0.041, 0.051)
            r = g.uniform(0.52, 0.971) + k * 0.308
            u, v = r * sin(a), r * cos(a)
            points.append((u, v, 0.087))
            m.disque(u, v, 0.091, g.uniform(0.018, 0.056), NYMPHE if i % 3 == 0 else NACRE, LAMPE, 7, 0.031)
        m.courbe(points, 0.012, "b5ced3", ÉMAIL, 6)
    for k in range(36):
        a = k * tau / 36
        u, w = 2.045 * sin(a), 2.045 * cos(a)
        with m.repere(u, w, 0.093):
            if k % 3 == 0:
                astre(m, 0.131, NACRE, mat=LAMPE, n=6, e=0.031)
            else:
                m.disque(0, 0, 0, 0.035, OR, LAITON, 8, 0.047)
    for k in range(120):
        a = tau * k / 120
        m.poutre(
            (2.231 * sin(a), 2.231 * cos(a), 0.054),
            (2.342 * sin(a), 2.342 * cos(a), 0.054),
            0.021 if k % 5 else 0.035,
            OR,
            LAITON,
        )
    with m.repere(0, 0, 0.119):
        croissant(m, 0.359, ton="ffdda5", mat=LAMPE, ep=0.076)
        with m.repere(0.132, 0.066, 0.059):
            astre(m, 0.153, MIEL, mat=LAMPE, n=8, e=0.04)


def armature(m):
    for s in (-1, 1):
        u = 2.466 * s
        # Entretoise, retour de la conduite et lecture de niveau à l'arrière.
        tour(
            m,
            (u, 0, 0),
            [
                (0.211, 0.361),
                (0.904, 0.361),
                (1.016, 0.299),
                (1.112, 0.236),
                (3.021, 0.209),
                (3.246, 0.377),
                (3.381, 0.376),
                (3.599, 0.252),
                (6.286, 0.177),
                (6.512, 0.344),
                (6.933, 0.344),
                (7.168, 0.171),
                (9.344, 0.134),
                (9.629, 0.34),
                (9.87, 0.284),
                (9.914, 0.091),
                (10.426, 0.021),
            ],
            BLEU,
            ÉMAIL,
            24,
        )
        for t, r in (
            (0.889, 0.362),
            (1.271, 0.259),
            (2.879, 0.263),
            (3.35, 0.381),
            (3.56, 0.285),
            (4.791, 0.263),
            (6.526, 0.354),
            (6.904, 0.354),
            (8.387, 0.21),
            (9.678, 0.357),
        ):
            cercle(m, (u, t, 0), r, 0.052, OR, LAITON, 24, frontal=False)
        for k in (-1, 1):
            m.courbe(
                [
                    (u, 1.107, k * 0.137),
                    (u, 3.396, k * 0.334),
                    (u, 4.267, k * 0.264),
                    (u, 8.938, k * 0.168),
                    (u, 9.608, k * 0.302),
                ],
                0.036,
                OR,
                LAITON,
                9,
            )
            # Une paire de volutes de renfort se rejoint sous le médaillon supérieur.
            m.courbe(
                [
                    (u, 6.744, k * 0.24),
                    (s * 2.965, 7.223, k * 0.255),
                    (s * 2.875, 8.124, k * 0.26),
                    (s * 2.078, 9.325, k * 0.314),
                    (s * 1.474, 9.628, k * 0.297),
                    (s * 0.047, 10.574, k * 0.132),
                ],
                0.083,
                BRONZE,
                LAITON,
                10,
                lisser=True,
            )
            m.courbe(
                [
                    (u, 9.532, k * 0.241),
                    (s * 1.711, 9.649, k * 0.311),
                    (s * 0.477, 10.112, k * 0.121),
                    (0, 10.526, k * 0.134),
                ],
                0.031,
                OR,
                LAITON,
                8,
            )
            m.poutre((s * 2.478, 3.241, k * 0.211), (s * 1.193, 4.46, k * 0.241), 0.133, BRONZE, LAITON)
        m.disque(u, CENTRE, 0, 0.266, OR, LAITON, 18, 1.061)
        m.boule((u, 10.19, 0), (0.137, 0.165, 0.137), MIEL, LAMPE, 14, 7)
        m.couronne(u, 2.608, -0.577, 0.111, 3.118, BRONZE, LAITON, 12)
        for j in range(24):
            m.bloc((u, 1.191 + j * 0.118, -0.686), (0.176 if j % 5 else 0.274, 0.029, 0.059), NACRE, ÉMAIL)
        m.couronne(u, 2.846, -0.577, 0.162, 0.065, NYMPHE, LAMPE, 15)
        for j in (1.176, 3.923):
            m.fut((u, j, -0.579), (u, j, 0), 0.059, 0.063, BRONZE, LAITON, 9)
    with m.repere(0, CENTRE, 0):
        m.disque(0, 0, -0.196, 2.472, "0e404a", ÉMAIL, 80, 0.157)
        for w in (-0.241, 0.067):
            cercle(m, (0, 0, w), 2.599, 0.103, OR, LAITON, 91)
        m.disque(0, 0, 0.351, 0.103, OR, LAITON, 18, 1.325)
        for u, v in ((1.104, 0.0), (-1.104, 0.0), (0.0, 1.104), (0.0, -1.104)):
            m.disque(u, v, 0.096, 0.082, OR, LAITON, 12, 0.529)
            m.disque(u, v, 0.371, 0.139, BRONZE, LAITON, 15, 0.058)
            m.disque(u, v, 0.421, 0.081, NYMPHE, ÉMAIL, 8, 0.051)
        with m.repere(0, 0, 0.541):
            couronne(m)
    with m.repere(0, CENTRE, -0.384, pi):
        for r, t in ((2.65, 0.094), (2.49, 0.044), (2.384, 0.024)):
            cercle(m, (0, 0, 0.0), r, t, OR, LAITON, 74)
        for j in range(36):
            a = tau * j / 36
            m.disque(sin(a) * 2.578, cos(a) * 2.578, 0.091, 0.064, JADE, ÉMAIL, 4, 0.073)
    with m.repere(0, 10.413, 0):
        m.disque(0, 0, 0, 0.535, ENCRE, ÉMAIL, 39, 0.32)
        for k in (-1, 1):
            with m.repere(0, 0, 0.163 * k, pi if k < 0 else 0):
                cercle(m, (0, 0, 0), 0.531, 0.052, OR, LAITON, 36)
                croissant(m, 0.414, ton="ffe5a7", mat=LAMPE, ep=0.031)
                with m.repere(0.157, 0, 0.094):
                    astre(m, 0.177, MIEL, mat=LAMPE, e=0.036)


def clepsydre(d, x, z):
    m = d.lot("Clepsydre")
    e = d.lot("EauLogis")
    d.pilier(x, z, 3.368, 1.013, n=44)
    d.pilier(x, z, 1.387, 10.278, n=29, plan=False)

    def p(u, v, w):
        return x + cos(AZIMUT) * u - sin(AZIMUT) * w, v, z + sin(AZIMUT) * u + cos(AZIMUT) * w

    with m.repere(x, 0, z, AZIMUT), e.repere(x, 0, z, AZIMUT):
        pied(m)
        fontaine(m, e)
        armature(m)
    impact = p(-1.248, 0, 1.956)
    d.plan["eau"] = [impact[0], impact[2]]
    d.mouvement("Aubes", p(0, 2.108, 2.001), AZIMUT, (127, 0, 0.041, "z"), aubes)
    # Entraixe de 1,104 m, 36 et 18 dents de même module, phasage d'une demi-dent.
    d.mouvement("Motrice", p(0, CENTRE, 0.217), AZIMUT, (36, 0, 0, "z"), roue, 0.732, 36, OR)
    for k in range(4):
        t = tau * k / 4
        d.mouvement(
            "Satellite",
            p(1.104 * cos(t), CENTRE + 1.104 * sin(t), 0.217),
            AZIMUT,
            (-72, 0, pi / 18 + t, "z"),
            roue,
            0.366,
            18,
            "bb734b",
        )
    d.mouvement("Firmament", p(0, CENTRE, -0.397), AZIMUT + pi, (9, 0, 0.139, "z"), carte_du_ciel)
    for i, (t, l, c, phase) in enumerate(
        ((-1, 1.623, NACRE, 1.004), (-12, 2.316, "ed8c49", -0.977), (-720, 2.456, NYMPHE, -1.741))
    ):
        d.mouvement(
            "Heure" + str(i), p(0, CENTRE, 0.687 + i * 0.089), AZIMUT, (t, 0, phase, "z"), aiguille, l, c, i == 0
        )
    d.lumiere(p(0.0, 2.911, 3.063), "79dce4", 5.093, 2.118, 1.753)
    d.lumiere(p(-0.038, 6.472, 4.117), "ffe6ba", 8.236, 4.037)
    d.lumiere(p(-0.756, 7.236, -3.867), "b5e3ff", 7.244, 3.571)
    for s in (-1, 1):
        d.lumiere(p(3.616 * s, 2.636, -1.181), "9fd5ee", 4.776, 2.271)
    d.repere("Clepsydre", x - 2.067, z + 3.696, 0)
