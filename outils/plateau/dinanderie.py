"""Travail du cuivre. Profils martelés et repoussés, ferrures, étamage et verres sertis."""

from math import sin, cos, tau, pi
from maillage import BOIS, LAITON, CUIVRE, FER, ÉTOFFE, ÉMAIL, LAMPE
from mobilier_interieur import CHENE, NOYER, BRONZE, OR
from profils import tour, cercle
from orfevrerie_logis import astre

ROUX = "b65937"
ROSE = "d07b53"
OMBRE = "723622"
BLEU = "2a535d"
ETAIN = "a9a8a2"
NUIT = "32475a"


def gong(m):
    """Le bouclier repose dans deux boucles. La face arrière est creuse et ourlée."""
    profil = [
        (-0.182, 1.389),
        (-0.142, 1.427),
        (-0.047, 1.441),
        (0.031, 1.411),
        (0.073, 1.331),
        (0.083, 1.274),
        (0.141, 1.226),
        (0.134, 1.161),
        (0.124, 1.127),
        (0.083, 1.092),
        (0.114, 0.913),
        (0.117, 0.452),
        (0.186, 0.402),
        (0.214, 0.334),
        (0.376, 0.187),
        (0.409, 0.091),
        (0.419, 0.016),
        (0.341, 0.027),
        (0.302, 0.163),
        (0.181, 0.273),
        (0.089, 0.371),
        (0.062, 0.416),
        (0.024, 1.087),
        (0.083, 1.196),
        (0.001, 1.312),
        (-0.156, 1.319),
        (-0.182, 1.389),
    ]
    tour(m, (0, 0, 0), profil, ROSE, CUIVRE, 88, frontal=True, nuance=0.036)
    for r, e, z, ton in (
        (1.411, 0.026, 0.031, OR),
        (1.323, 0.018, 0.082, OMBRE),
        (1.128, 0.021, 0.131, OR),
        (0.902, 0.019, 0.119, BRONZE),
        (0.868, 0.011, 0.123, OR),
        (0.449, 0.018, 0.118, BRONZE),
        (0.361, 0.041, 0.197, OR),
    ):
        cercle(m, (0, 0, z), r, e, ton, LAITON, 74)
    for i in range(24):
        a = tau * i / 24
        x, y = sin(a), cos(a)
        m.boule((1.226 * x, 1.226 * y, 0.15), (0.047, 0.048, 0.042), OR, LAITON, 9, 6)
        m.boule((1.031 * x, 1.031 * y, 0.091), (0.053, 0.056, 0.041), OMBRE, CUIVRE, 10, 6)
        long = 0.403 if i % 2 == 0 else 0.233
        m.courbe(
            [
                (0.468 * x, 0.468 * y, 0.123),
                ((0.463 + 0.374 * long) * x + 0.044 * y, (0.463 + 0.374 * long) * y - 0.044 * x, 0.133),
                ((0.433 + long) * x, (0.433 + long) * y, 0.124),
            ],
            [0.016, 0.063, 0.01],
            OR,
            LAITON,
            8,
        )
    for i in range(8):
        a = tau * i / 8 + pi / 8
        m.disque(0.749 * sin(a), 0.749 * cos(a), 0.137, 0.061, BRONZE, LAITON, 12, 0.039)
        m.disque(0.749 * sin(a), 0.749 * cos(a), 0.153, 0.041, BLEU, ÉMAIL, 9, 0.046)
    m.disque(0, 0, 0.406, 0.098, OR, LAITON, 16, 0.061)
    for k in (-1, 1):
        m.courbe(
            [
                (k * 0.632, 1.201, -0.218),
                (k * 0.668, 1.521, -0.083),
                (k * 0.658, 1.553, 0.071),
                (k * 0.634, 1.236, 0.134),
            ],
            0.031,
            BRONZE,
            LAITON,
            10,
        )
        m.boule((k * 0.634, 1.227, 0.129), (0.081, 0.081, 0.034), OMBRE, CUIVRE, 11, 6)


def support_gong(m):
    for k in (-1, 1):
        x = 1.673 * k
        for y, w, h, p, t in (
            (0.126, 0.434, 0.247, 1.056, NOYER),
            (0.34, 0.36, 0.19, 0.427, CHENE),
            (1.846, 0.196, 3.211, 0.233, NOYER),
            (3.211, 0.277, 0.221, 0.329, CHENE),
            (3.434, 0.341, 0.133, 0.361, NOYER),
        ):
            m.taille_douce((x, y, 0), (w, h, p), t, BOIS)
        for v in (0.229, 0.421, 2.978, 3.389):
            m.taille_douce((x, v, 0), (0.368, 0.078, 0.387), BRONZE, LAITON)
        for s in (-1, 1):
            m.poutre((x, 0.177, s * 0.442), (x, 0.847, 0.045 * s), 0.108, CHENE, BOIS)
        for j in range(5):
            m.disque(x, 0.943 + 0.406 * j, 0.124, 0.048, OR, LAITON, 4, 0.034)
    m.taille_douce((0, 3.341, 0.0), (4.141, 0.163, 0.247), NOYER, BOIS)
    m.taille_douce((0, 3.437, 0.0), (4.169, 0.048, 0.251), OR, LAITON)
    m.fut((-1.696, 3.165, 0), (1.698, 3.165, 0), 0.059, 0.059, BRONZE, LAITON, 14)
    for k in (-1, 1):
        m.disque(k * 0.658, 3.172, 0.028, 0.093, OR, LAITON, 14, 0.118)
    # Mailloche sous le crochet de droite.
    m.courbe([(1.679, 2.193, 0.114), (1.679, 2.193, 0.333), (1.646, 1.991, 0.332)], 0.022, OR, LAITON, 7)
    m.fut((1.65, 2.09, 0.331), (1.373, 1.191, 0.296), 0.033, 0.049, CHENE, BOIS, 11)
    m.fut((1.178, 1.191, 0.296), (1.559, 1.191, 0.296), 0.109, 0.123, "8f4234", ÉTOFFE, 17)
    for x in (1.221, 1.514):
        m.fut((x, 1.191, 0.296), (x + 0.029, 1.191, 0.296), 0.13, 0.13, OR, LAITON, 17)


def bassine(m, mode):
    ton = ROUX if mode == 0 else ROSE if mode == 1 else "cf8443"
    tour(
        m,
        (0, 0, 0),
        [
            (0, 0.191),
            (0.016, 0.229),
            (0.052, 0.274),
            (0.144, 0.326),
            (0.248, 0.341),
            (0.314, 0.369),
            (0.354, 0.375),
            (0.373, 0.362),
            (0.365, 0.337),
            (0.214, 0.304),
            (0.096, 0.241),
            (0.068, 0.173),
            (0.063, 0.014),
        ],
        ton,
        CUIVRE,
        30,
        boucher=True,
        nuance=0.042,
    )
    m.couronne(0, 0.026, 0, 0.19, 0.052, ton, CUIVRE, 23)
    cercle(m, (0, 0.354, 0), 0.372, 0.013, OR, LAITON, 30, frontal=False)
    if mode == 1:
        tour(
            m,
            (0, 0, 0),
            [(0.077, 0.027), (0.078, 0.173), (0.104, 0.243), (0.222, 0.309), (0.363, 0.338)],
            ETAIN,
            FER,
            30,
            boucher=True,
        )
    for k in (-1, 1):
        with m.repere(0.341 * k, 0.237, 0, k * pi * 0.5):
            m.courbe(
                [(-0.124, 0, 0), (-0.13, 0.032, -0.136), (0.127, 0.032, -0.136), (0.124, 0, 0)],
                0.019,
                BRONZE,
                LAITON,
                8,
            )
            for x in (-0.127, 0.127):
                m.boule((x, 0, 0.029), (0.043, 0.039, 0.061), OR, LAITON, 10, 5)
    if mode == 2:
        for i in range(22):
            a = tau * i / 22
            with m.repere(a=a):
                m.disque(0, 0.182, 0.334, 0.026, OMBRE, CUIVRE, 9, 0.021)
                m.disque(0, 0.182, 0.342, 0.019, OR, LAITON, 8, 0.014)


def bouilloire(m, mode):
    ton = (ROUX, ROSE, "c78647")[mode]
    tour(
        m,
        (0, 0, 0),
        [
            (0, 0.18),
            (0.017, 0.218),
            (0.065, 0.253),
            (0.147, 0.268),
            (0.277, 0.226),
            (0.332, 0.176),
            (0.341, 0.098),
            (0.346, 0.061),
        ],
        ton,
        CUIVRE,
        27,
        boucher=True,
        nuance=0.043,
    )
    for y, r in ((0.041, 0.242), (0.221, 0.252), (0.336, 0.171)):
        cercle(m, (0, y, 0), r, 0.012, OR, LAITON, 28, frontal=False)
    tour(
        m,
        (0, 0.339, 0),
        [(0, 0.18), (0.032, 0.169), (0.063, 0.056), (0.081, 0.021), (0.103, 0.051), (0.138, 0.032)],
        BRONZE,
        LAITON,
        23,
        boucher=True,
    )
    m.courbe(
        [(0.208, 0.109, 0), (0.332, 0.133, 0), (0.438, 0.289, 0), (0.466, 0.351, 0), (0.531, 0.391, 0)],
        [0.087, 0.072, 0.044, 0.039, 0.051],
        ton,
        CUIVRE,
        15,
        lisser=True,
    )
    m.fut((0.521, 0.39, 0), (0.539, 0.401, 0), 0.055, 0.052, OR, LAITON, 13)
    m.fut((0.539, 0.401, 0), (0.544, 0.404, 0), 0.039, 0.039, OMBRE, CUIVRE, 13)
    for k in (-1, 1):
        m.disque(0, 0.244, k * 0.242, 0.056, BRONZE, LAITON, 12, 0.044)
    with m.repere(a=pi / 2):
        m.courbe(
            [(0.258 * cos(pi * i / 20), 0.249 + 0.46 * sin(pi * i / 20), 0) for i in range(21)],
            0.024,
            BRONZE,
            LAITON,
            9,
        )
        m.courbe(
            [(0.258 * cos(pi * i / 20), 0.249 + 0.46 * sin(pi * i / 20), 0) for i in range(6, 15)],
            0.039,
            NOYER,
            BOIS,
            11,
        )


def poele(m, r, mode):
    """Le dos est tourné vers l'allée, le manche percé reçoit le crochet."""
    ton = (ROSE, ROUX, "a96b41")[mode]
    tour(
        m,
        (0, 0, 0),
        [
            (-0.41 * r, r),
            (-0.32 * r, 0.961 * r),
            (-0.15 * r, 0.842 * r),
            (-0.007 * r, 0.681 * r),
            (0.021 * r, 0.58 * r),
            (0.021 * r, 0.022 * r),
        ],
        ton,
        CUIVRE,
        27,
        boucher=True,
        frontal=True,
        nuance=0.071,
    )
    cercle(m, (0, 0, -0.413 * r), r, 0.019, BRONZE, LAITON, 27)
    cercle(m, (0, 0, 0.019 * r), 0.579 * r, 0.009, OR, LAITON, 27)
    m.disque(0, 0, -0.381 * r, 0.94 * r, ETAIN, FER, 27, 0.013)
    m.poutre((0, 0.842 * r, -0.238 * r), (0, r + 0.476, -0.277 * r), 0.042, BRONZE, LAITON, 0.061)
    m.fut((0, r + 0.126, -0.274 * r), (0, r + 0.41, -0.28 * r), 0.034, 0.046, NOYER, BOIS, 10)
    cercle(m, (0, r + 0.512, -0.282 * r), 0.05, 0.011, OR, LAITON, 12)


def tulipe(m, v):
    """Découpe de la cage sur six arêtes. Chaque pétale est ourlé de cuivre."""
    ton = ("ca7321", "4fc3ad", "d8698e", "efc974")[v]
    h = (1.03, 1.176, 0.981, 1.149)[v]
    r = (0.399, 0.309, 0.407, 0.316)[v]
    for k in (-1, 1):
        for j in (0, 1):
            cercle(
                m,
                (0, k * h * (0.307 + 0.024 * j), 0),
                r * (0.916 + 0.034 * j),
                0.029 if j else 0.016,
                ROSE,
                CUIVRE,
                18,
                frontal=False,
            )
        tour(
            m,
            (0, k * 0.359 * h, 0),
            [(k * 0.017, r * 0.876), (k * 0.137, 0.134), (k * 0.201, 0.057), (k * 0.231, 0.104)],
            ROUX,
            CUIVRE,
            13,
            boucher=True,
        )
    m.boule((0, -0.628 * h, 0), (0.066, 0.098, 0.066), OR, LAITON, 12, 6)
    for i in range(6):
        a = tau * i / 6
        with m.repere(a=a):
            m.courbe(
                [
                    (0, 0.51 * h, 0.077),
                    (0, 0.311 * h, r * 0.914),
                    (0, 0.041 * h, r * 1.012),
                    (0, -0.311 * h, r * 0.915),
                    (0, -0.523 * h, 0.077),
                ],
                0.027,
                BRONZE,
                LAITON,
                8,
            )
            m.boule((0, 0, r), (0.063, 0.108, 0.073), ROSE, CUIVRE, 10, 5)
        with m.repere(a=a + pi / 6):
            for k in (-1, 1):
                m.courbe(
                    [
                        (0, -0.307 * h, r * 0.781),
                        (k * r * 0.417, -0.143 * h, r * 0.851),
                        (k * r * 0.416, 0.149 * h, r * 0.856),
                        (0, 0.306 * h, r * 0.777),
                    ],
                    0.011,
                    OR,
                    LAITON,
                    7,
                )
            m.disque(0, 0.0, r * 0.864, 0.113, BLEU, ÉMAIL, 6, 0.037)
            with m.repere(0, 0, r * 0.895):
                astre(m, 0.081, OR, n=7)
    tour(
        m,
        (0, 0, 0),
        [
            (-h * 0.342, r * 0.795),
            (-h * 0.181, r * 0.814),
            (0, r * 0.831),
            (0.216 * h, r * 0.815),
            (0.339 * h, r * 0.777),
        ],
        ton,
        LAMPE,
        12,
        boucher=True,
    )
    cercle(m, (0, 0.61 * h, 0), 0.089, 0.018, BRONZE, LAITON, 17)


def etoile(m):
    """Cercle du mobile solaire. La sphère centrale repose sur un axe distinct."""
    for r in (0.949, 1.056):
        cercle(m, (0, 0.0, 0), r, 0.024, ROSE, CUIVRE, 52, frontal=False)
    for i in range(12):
        with m.repere(a=tau * i / 12):
            m.couronne(0, 0, 1.001, 0.066, 0.094, OR, LAITON, 9)
            m.poutre((0, 0, 1.066), (0, -0.332 - 0.133 * cos(i * 0.821), 1.187), 0.019, OR, LAITON)
            with m.repere(0, -0.449 - 0.133 * cos(i * 0.821), 1.187):
                if i % 2 == 0:
                    astre(m, 0.153, OR, n=8, e=0.033)
                    m.disque(0, 0, 0.017, 0.041, BLEU, ÉMAIL, 9, 0.03)
                else:
                    cercle(m, (0, 0, 0), 0.128, 0.017, OR, LAITON, 18)
                    m.boule((0, 0, 0), (0.074, 0.112, 0.072), ROSE, CUIVRE, 11, 7)
            if i % 3 == 0:
                m.poutre((0, 0, 0.996), (0, 0.622, 0.073), 0.023, BRONZE, LAITON)
    m.couronne(0, 0.627, 0, 0.098, 0.091, OR, LAITON, 15)
