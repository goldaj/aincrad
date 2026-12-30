"""Fer Noir. Coupole et porte visibles depuis la place, galerie au sol de la Cité."""

from math import sin, cos, tau, pi

from maillage import GRÈS, FER, LAITON, ÉMAIL, melange
from bati_formes import BRONZE, FER_NOIR
from bati_relief import chanfrein, anneau
from bati_topiaires import arbre_du_parvis, courtine, ifs_du_palais
from profils import tour, cercle
from bati_narthex import auvent, ogive_du_palais
from bati_plan import AXE_AIGUILLE

ETAIN = "8796a2"
BLEU = "475767"
ANTHRACITE = "28313f"
NUIT = "191e2c"


def aiguille(m, x, z, fut, fleche, r):
    """Deux lanternons superposés, sans accroître l'emprise du bâtiment."""
    n = m.echelle(20, 14, 9)
    o = x, 0, z
    h = 28
    col = fut * (0.799 if fut > 70 else 0.856)
    r2 = r * 0.678
    tour(
        m,
        o,
        [
            (h - 2, r * 1.289),
            (h + 7, r),
            (col - 1.62, r * 0.956),
            (col + 0.478, r * 0.884),
            (col + 1.266, r2),
            (fut, r2 * 0.948),
        ],
        "566579",
        FER,
        n,
        nuance=0.17,
    )
    for y, k in ((h + 5, 1.12), (col, 1.065), (fut, 0.852)):
        q = r * k
        tour(
            m,
            o,
            [
                (y - 1.6, q * 0.773),
                (y - 0.171, q),
                (y + 0.621, q),
                (y + 0.822, q * 0.93),
                (y + 1.079, q * 0.673),
            ],
            ANTHRACITE,
            FER,
            n,
        )
        m.couronne(x, y + 0.595, z, q * 1.012, 0.274, ETAIN, FER, n)
        if m.lisible:
            m.couronne(x, y, z, q * 1.014, 0.199, BRONZE, LAITON, n)
            for i in range(8):
                a = tau * i / 8
                m.fut(
                    (x + q * 0.688 * cos(a), y - 2.013, z + q * 0.688 * sin(a)),
                    (x + q * 0.965 * cos(a), y - 0.361, z + q * 0.965 * sin(a)),
                    q * 0.041,
                    q * 0.116,
                    BLEU,
                    FER,
                    6,
                )
    tour(
        m,
        o,
        [(fut + 0.58, r * 0.797), (fut + 2, r * 0.658), (fleche - 3.1, 0.19), (fleche, 0.013)],
        "4c5366",
        FER,
        n,
        nuance=0.207,
    )
    if m.lisible:
        m.couronne(x, fleche - 2.305, z, r * 0.099, 0.674, ETAIN, FER, n)
        for i in range(8):
            a = tau * i / 8

            def sur(hauteur, rayon):
                return x + rayon * cos(a), hauteur, z + rayon * sin(a)

            m.fut(sur(fut + 0.802, 0.792 * r), sur(fleche - 3.12, 0.182), 0.127, 0.027, ETAIN, FER, 5)
            m.poutre(sur(h + 6, r), sur(col - 1.583, r * 0.953), 0.264, "abbbb6", FER)
            m.poutre(sur(col + 0.64, r2), sur(fut - 0.483, r2 * 0.962), 0.186, "c1cdc4", FER)
            m.fut(sur(col + 0.481, r), sur(col + 2.141, r * 0.835), 0.279, 0.044, ETAIN, FER, 6)


def calotte(m):
    """Révolution lisse barrée de joints fins. Le rayon diminue derrière la loggia."""
    n = m.echelle(72, 48, 32)
    p = m.echelle(24, 16, 10)
    r = 29.61
    z = 105

    def galbe(i):
        a = pi * 0.498 * i / p
        return 40.71 + 27.67 * sin(a), r * cos(a)

    tour(
        m,
        (0, 0, z),
        [(24.18, 30.64), (34.284, 30.676), (38.291, 30.462), (39.695, 30.667), (40.726, 29.604)],
        BLEU,
        FER,
        n,
    )
    for y, rayon, ep, ton, mat in (
        (38.169, 30.72, 0.26, ETAIN, FER),
        (39.592, 30.71, 0.127, BRONZE, LAITON),
        (40.825, 29.944, 0.314, ANTHRACITE, FER),
    ):
        m.couronne(0, y, z, rayon, ep, ton, mat, n)
    tour(m, (0, 0, z), [galbe(i) for i in range(p + 1)], "3f4b47", FER, n, nuance=0.045)
    for j in range(16):
        a = j * tau / 16
        points = []
        for i in range(p):
            y, q = galbe(i)
            points.append((q * cos(a), y, z + q * sin(a)))
        m.courbe(points, [0.196 - 0.127 * i / p for i in range(p)], "5e695f", FER, m.echelle(5, 4, 3))
    tour(
        m,
        (0, 7.774, z),
        [
            (60.291, 4.412),
            (60.751, 3.719),
            (61.340, 1.18),
            (62.469, 0.8),
            (64.057, 0.304),
            (64.770, 0.857),
            (65.841, 0.463),
            (69.720, 0.029),
        ],
        "a88859",
        LAITON,
        m.echelle(24, 14, 8),
    )
    m.fut((-1.775, 72.74, z), (1.775, 72.74, z), 0.188, 0.188, ETAIN, FER, 8)
    auvent(m)
    for s in (-1, 1):
        # Deux tours portées par les flancs du porche. Les pointes restent
        # sous le creux maximal de la sous-face de pierre (90,4 m).
        x, z = AXE_AIGUILLE * s, 141.54
        tour(
            m,
            (x, 0, z),
            [
                (-0.817, 6.293),
                (1.05, 6.293),
                (1.32, 6.088),
                (2.21, 6.387),
                (2.916, 5.888),
                (19.535, 5.651),
                (20.931, 5.944),
                (23.303, 5.924),
                (24.993, 6.446),
                (25.293, 6.519),
                (26.11, 5.78),
                (29.767, 4.264),
            ],
            ANTHRACITE,
            FER,
            m.echelle(28, 16, 12),
        )
        for y, rayon, ep in (
            (1.24, 6.351, 0.206),
            (2.197, 6.428, 0.155),
            (20.942, 6.038, 0.183),
            (23.231, 6.018, 0.117),
            (25.293, 6.668, 0.267),
            (28.01, 5.283, 0.258),
        ):
            m.couronne(x, y, z, rayon, ep, ETAIN, FER, m.echelle(28, 16, 12))
        for j in range(12):
            a = tau * j / 12
            with m.repere(x - 5.67 * sin(a), 0, z + 5.67 * cos(a), a):
                m.bloc((0, 11.914, 0), (0.721, 18.19, 0.664), BLEU, FER)
                m.bloc((0, 19.758, 0.022), (1.023, 0.712, 0.912), ETAIN, FER)
                if m.lisible:
                    m.bloc((0, 11.98, 0.342), (0.162, 14.742, 0.074), BRONZE, LAITON)
                    m.disque(0, 4.353, 0.349, 0.463, ETAIN, FER, 10, 0.142)
                    m.disque(0, 4.353, 0.467, 0.314, "233549", ÉMAIL, 10, 0.118)
        courtine(m, x, 25.44, z + 6.283, 4.638, 19.416, "Aiguille/" + str(s))
        aiguille(m, x, z, 73.41, 88.53, 2.514)
        aiguille(m, s * 38.6, 122.61, 53.46, 66.53, 1.998)
        m.bloc((s * 47.064, 26.01, 78.029), (24.342, 12.624, 24.047), BLEU, FER)
        m.bloc((s * 47.064, 32.4, 78.029), (24.911, 1.663, 24.311), ANTHRACITE, FER)
        for i in range(6):
            x = s * (37.694 + 3.718 * i)
            m.bloc((x, 29.027, 90.132), (2.493, 4.949, 0.412), NUIT, FER)
            m.bloc((x, 28.961, 90.406), (1.865, 4.264, 0.162), ETAIN, ÉMAIL)


def sol(m):
    """Dallage de la galerie. La pente suit celle du parvis jusqu'à la porte."""

    def dalle(x0, x1, z0, z1, h, ton, mat=GRÈS):
        m.face([(x, h - z * 0.00125, z) for x, z in ((x0, z0), (x0, z1), (x1, z1), (x1, z0))], ton, mat)

    dalle(-15, 15, 93.25, 134.839, 0.02, "1c2738")
    n = m.echelle(19, 12, 2)
    for i in range(n):
        a, b = 93.4 + i * 41.426 / n, 93.4 + (i + 1) * 41.426 / n - 0.021
        for s in (-1, 1):
            for j, (xmin, xmax, c) in enumerate(
                (
                    (0.011, 2.079, "495362"),
                    (2.099, 4.421, "435569"),
                    (4.442, 4.621, "ac8753"),
                    (4.642, 4.85, "212f41"),
                    (4.87, 5.02, "a3b2bb"),
                    (5.041, 7.625, "364657"),
                    (7.646, 10.698, "314055"),
                    (10.714, 14.893, "2b3c45"),
                )
            ):
                x0, x1 = sorted([xmin * s, xmax * s])
                dalle(
                    x0,
                    x1,
                    a,
                    b,
                    0.042,
                    melange(c, 0.968 + 0.087 * cos(j * 9.39 + i * 13)),
                    LAITON if j == 2 else GRÈS,
                )
    if m.lisible:
        for i in range(1, 6):
            z = 94.4 + i * 6.844
            for s in (-1, 1):
                for x, w in ((0.1, 1.238), (2.302, 0.783)):
                    m.face(
                        [
                            (a * s, 0.061 - b * 0.00125, b)
                            for a, b in ((x, z), (x + w, z + 1.25), (x + w, z + 1.413), (x, z + 0.173))
                        ],
                        "8193a3",
                        FER,
                    )


def colonnade(m, s):
    """Balustrade à hauteur de taille entre le visiteur et les colonnes d'acier."""
    n = m.echelle(24, 16, 10)
    m.bloc((s * 25.636, 11.02, 106.0), (21.728, 26.048, 51.0), ANTHRACITE, FER)
    m.bloc((s * 13.926, 9.09, 111.96), (1.803, 22.407, 35.81), "222639", FER)
    for y, h, ep, c in (
        (0.568, 1.859, 0.661, NUIT),
        (1.54, 0.12, 0.714, BLEU),
        (19.438, 2.314, 0.657, BLEU),
        (21.01, 0.471, 0.887, ETAIN),
    ):
        m.bloc((s * 12.911, y, 111.949), (ep, h, 35.491), c, FER)
    axes = (98.75, 107.93, 117.515, 126.6)
    for j, z in enumerate(axes):
        p = (s * 9.831, 0, z)
        tour(
            m,
            p,
            [
                (-0.411, 1.637),
                (0.238, 1.64),
                (0.32, 1.514),
                (0.522, 1.514),
                (0.646, 1.726),
                (0.877, 1.602),
                (0.957, 1.435),
                (1.23, 1.311),
                (17.92, 1.224),
                (18.83, 1.246),
                (19.547, 1.787),
                (20.173, 1.803),
                (20.465, 1.912),
                (21.071, 1.912),
            ],
            "454454",
            FER,
            n,
            nuance=0.036,
        )
        m.bloc((p[0], 21.212, z), (4.311, 1.62, 4.316), ETAIN, FER)
        m.bloc((p[0], 22.61, z), (4.093, 2.935, 4.119), NUIT, FER)
        m.bloc((s * 12.997, 9.831, z), (1.476, 21.842, 1.964), FER_NOIR, FER)
        if m.lisible:
            for y, q, ep, c in (
                (0.436, 1.539, 0.083, ETAIN),
                (1.239, 1.326, 0.054, BRONZE),
                (18.964, 1.369, 0.112, ETAIN),
                (19.771, 1.832, 0.164, NUIT),
            ):
                cercle(m, (p[0], y, z), q, ep, c, LAITON if c == BRONZE else FER, n, frontal=False, pans=5)
            if j < 3:
                with m.repere(12.997 * s, 0, 0.5 * (z + axes[j + 1]), s * pi / 2):
                    m.bloc((0, 9.524, 0), (5.63, 16.393, 0.335), NUIT, FER)
                    for k in (-1, 1):
                        m.bloc((k * 1.856, 8.678, 0.214), (0.423, 11.029, 0.257), ANTHRACITE, FER)
                        m.bloc((k * 1.856, 8.679, 0.364), (0.054, 10.773, 0.081), "346788", ÉMAIL)
                    m.disque(0, 16.035, 0.328, 0.666, NUIT, FER, 16, 0.47)
                    anneau(m, (0, 16.032, 0.539), 0.59, 0.086, 0.056, BLEU, FER)
                    m.disque(0, 16.036, 0.581, 0.411, "162139", ÉMAIL, 16, 0.168)

    # Reprise de la dernière travée au retour du portail, sur le même sol.
    # Le fût court se prolonge au-delà du bandeau jusqu'au plafond.
    tour(
        m,
        (s * 9.68, 0, 129.51),
        [
            (-0.391, 1.108),
            (0.636, 1.161),
            (0.772, 1.198),
            (1.216, 1.031),
            (18.19, 0.951),
            (19.042, 1.267),
            (20.833, 1.281),
        ],
        "495263",
        FER,
        n,
        nuance=0.024,
    )
    m.bloc((s * 9.68, 21.85, 129.51), (2.675, 2.339, 2.614), ETAIN, FER)

    # La seconde file reçoit la retombée du bandeau à mi-hauteur.
    # Deux piles rapprochées flanquent le panneau de ferronnerie.
    for z in (100.647, 108.58, 111.18, 118.995, 126.168):
        p = (11.91 * s, 0, z)
        tour(
            m,
            p,
            [
                (-0.33, 1.053),
                (0.884, 1.024),
                (1.19, 0.924),
                (1.448, 0.795),
                (9.804, 0.772),
                (10.129, 0.868),
                (10.297, 1.065),
                (10.493, 1.114),
                (10.633, 1.091),
                (10.721, 0.783),
                (17.524, 0.766),
                (18.16, 0.997),
                (18.521, 1.117),
                (18.948, 1.163),
                (20.917, 1.194),
            ],
            "384150",
            FER,
            n,
        )
        for y, h, rr, c in (
            (1.132, 0.085, 1.012, BLEU),
            (10.528, 0.089, 1.179, ETAIN),
            (18.313, 0.262, 1.062, BLEU),
            (19.067, 0.182, 1.217, ETAIN),
        ):
            m.couronne(p[0], y, z, rr, h, c, FER, n)
    x = 7.513 * s
    for h, w, d, c in (
        (-0.121, 0.286, 0.271, ANTHRACITE),
        (0.036, 0.265, 0.058, BLEU),
        (0.905, 0.331, 0.074, ETAIN),
        (1.018, 0.416, 0.169, NUIT),
        (1.137, 0.389, 0.073, ETAIN),
    ):
        chanfrein(m, (x, h, 112.106), (w, d, 34.934), c, FER, 2, min(0.026, d * 0.21))
    for j in range(9):
        z = 94.956 + j * 4.277
        chanfrein(m, (x, 0.434, z), (0.244, 0.958, 0.224), BLEU, FER, 1, 0.021)
        if not m.lisible or j == 8:
            continue
        for k in range(1, 8):
            zz = z + k * 4.277 / 8
            m.bloc((x, 0.443, zz), (0.181, 0.919, 0.178), ANTHRACITE, FER)
            if m.pres:
                m.bloc((x, 0.086, zz), (0.198, 0.082, 0.193), FER_NOIR, FER)
                m.bloc((x, 0.859, zz), (0.193, 0.074, 0.186), BLEU, FER)


def cour_du_palais(m):
    calotte(m)
    sol(m)
    m.bloc((0, 11.264, 90.929), (29.956, 25.39, 4.543), "303c4b", FER)
    m.bloc((0, 24.34, 110.845), (72.989, 2.055, 41.31), ANTHRACITE, FER)
    m.bloc((0, 24.213, 130.9), (76.0, 2.057, 4.84), BLEU, FER)
    for i in range(5):
        z = 94.25 + 9.134 * i
        m.bloc((0, 22.881, z), (29.892, 1.368, 1.697), BLEU, FER)
        if m.lisible and i != 4:
            m.bloc((0, 23.117, z + 4.441), (14.334, 0.581, 6.937), NUIT, FER)
            m.couronne(0, 22.601, z + 4.441, 3.043, 0.681, ANTHRACITE, FER, 16)
            m.couronne(0, 22.206, z + 4.441, 0.568, 0.132, "425579", ÉMAIL, 16)
    for s in (-1, 1):
        colonnade(m, s)
        m.bloc((s * 15.774, 11.558, 132.54), (3.211, 25.948, 5.121), ANTHRACITE, FER)
        m.bloc((s * 18.793, 16.877, 131.547), (4.697, 15.148, 2.777), BLEU, FER)
        ifs_du_palais(m, s)
    ogive_du_palais(m)
    with m.repere(z=156.82):
        arbre_du_parvis(m)
