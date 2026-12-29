"""Fer Noir. Coupole et porte visibles depuis la place, galerie au sol de la Cité."""

from math import sin, cos, tau, pi

from maillage import GRÈS, FER, LAITON, ÉMAIL, melange
from bati_formes import BRONZE, FER_NOIR
from bati_relief import cabochon, chanfrein, anneau, palmette
from bati_topiaires import arbre_du_parvis, courtine
from profils import tour, cercle, cintre, voussure, proportionner

ETAIN = "8796a2"
BLEU = "475767"
ANTHRACITE = "28313f"
NUIT = "191e2c"
PERLE = "c2ced0"


def aiguille(m, x, z, fut, fleche, r):
    """Deux lanternons superposés, sans accroître l'emprise du bâtiment."""
    n = m.echelle(20, 14, 9)
    o = x, 0, z
    h = 28
    r2 = r * 0.678
    tour(
        m,
        o,
        [
            (h - 2, r * 1.289),
            (h + 7, r),
            (fut * 0.686, r * 0.956),
            (fut * 0.706, r * 0.884),
            (fut * 0.716, r2),
            (fut, r2 * 0.948),
        ],
        "566579",
        FER,
        n,
        nuance=0.17,
    )
    for y, k in ((h + 5, 1.12), (fut * 0.699, 1.065), (fut, 0.852)):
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
            m.poutre(sur(h + 6, r), sur(fut * 0.687, r * 0.953), 0.216, "9da9b3", FER)


def calotte(m):
    """Révolution lisse barrée de joints fins. Le rayon diminue derrière la loggia."""
    n = m.echelle(72, 48, 32)
    p = m.echelle(24, 16, 10)
    r = 27.996
    z = 105

    def galbe(i):
        a = pi * 0.498 * i / p
        return 34.375 + 26.23 * sin(a), r * cos(a)

    tour(m, (0, 0, z), [(30.0, 29.54), (31.96, 29.743), (33.145, 28.46), (34.41, 27.98)], BLEU, FER, n)
    for y, rayon, ep, ton, mat in (
        (31.854, 29.9, 0.26, ETAIN, FER),
        (33.047, 28.91, 0.127, BRONZE, LAITON),
        (34.467, 28.445, 0.314, ANTHRACITE, FER),
    ):
        m.couronne(0, y, z, rayon, ep, ton, mat, n)
    tour(m, (0, 0, z), [galbe(i) for i in range(p + 1)], "333945", FER, n, nuance=0.045)
    for j in range(16):
        a = j * tau / 16
        points = []
        for i in range(p):
            y, q = galbe(i)
            points.append((q * cos(a), y, z + q * sin(a)))
        m.courbe(points, [0.196 - 0.127 * i / p for i in range(p)], "555965", FER, m.echelle(5, 4, 3))
    tour(
        m,
        (0, 0, z),
        [
            (60.291, 4.412),
            (60.751, 3.719),
            (61.340, 1.18),
            (62.469, 0.8),
            (64.057, 0.304),
            (64.770, 0.857),
            (65.841, 0.371),
            (69.720, 0.029),
        ],
        "a88859",
        LAITON,
        m.echelle(24, 14, 8),
    )
    # La petite couronne en avant prolonge le reflet de la grande coupole.
    tour(
        m,
        (0, 0, 117.28),
        [
            (23.4, 17.844),
            (32.4, 17.844),
            (33.175, 18.271),
            (34.08, 17.76),
            (36.33, 15.92),
            (39.94, 11.93),
            (42.47, 7.777),
            (43.76, 3.912),
            (43.96, 0.21),
        ],
        "424b56",
        FER,
        m.echelle(56, 36, 24),
    )
    for h, rayon, ep, c in (
        (24.69, 18.432, 0.61, BLEU),
        (31.64, 18.27, 0.21, ETAIN),
        (32.77, 18.692, 0.573, ANTHRACITE),
        (33.236, 18.45, 0.199, ETAIN),
    ):
        m.couronne(0, h, 117.28, rayon, ep, c, FER, n)
    for j in range(-14, 15):
        a = tau * j / 56
        with m.repere(-17.82 * sin(a), 0, 117.28 + 17.82 * cos(a), a):
            m.bloc((0, 31.247, 0), (0.815, 2.846, 1.016), ANTHRACITE, FER)
            m.bloc((0, 32.084, 0.326), (1.258, 0.772, 1.123), BLEU, FER)
            if m.lisible:
                m.bloc((0, 28.28, 0), (0.127, 4.481, 0.261), ETAIN, FER)
                m.fut((0, 28.691, 0), (0, 30.284, 0), 0.064, 0.448, BLEU, FER, 5)
                m.disque(0, 31.347, 0.567, 0.211, BRONZE, LAITON, 8, 0.164)
    for s in (-1, 1):
        # Deux tours portées par les flancs du porche. Les pointes restent
        # sous le creux maximal de la sous-face de pierre (90,4 m).
        x, z = 47.04 * s, 137.76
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
        aiguille(m, x, z, 70.966, 89.297, 2.834)
        aiguille(m, s * 39.58, 122.61, 48.176, 63.104, 1.839)
        m.bloc((s * 47.064, 26.01, 78.029), (24.342, 12.624, 24.047), BLEU, FER)
        m.bloc((s * 47.064, 32.4, 78.029), (24.911, 1.663, 24.311), ANTHRACITE, FER)
        for i in range(6):
            x = s * (37.694 + 3.718 * i)
            m.bloc((x, 29.027, 90.132), (2.493, 4.949, 0.412), NUIT, FER)
            m.bloc((x, 28.961, 90.406), (1.865, 4.264, 0.162), ETAIN, ÉMAIL)


def ogive_du_palais(m):
    n = m.echelle(18, 12, 8)

    def profil(r, y):
        # Pointe à deux naissances presque tangentes au piédroit.
        # L'arrondi ralentit avant la clef et laisse lire la pointe de loin.
        def point(i):
            t = i / n
            q = 1.0 - t
            return r * q * (q * q + 3 * q * t + 2.043 * t * t), 12.91 + y * t * (
                1.398 * q * q + 1.993 * q * t + t * t
            )

        return [(r, -0.84)] + [point(i) for i in range(n + 1)]

    cintre(m, profil(8.574, 8.27), 29.79, 24.436, 136.249, 129.478, PERLE, GRÈS, voute="495267")
    for r, h, z, ep, c, mat in (
        (8.544, 8.27, 136.211, 0.271, ANTHRACITE, FER),
        (8.978, 8.73, 136.312, 0.196, ETAIN, FER),
        (9.329, 9.147, 136.303, 0.082, BRONZE, LAITON),
    ):
        if m.lisible or ep > 0.214:
            voussure(m, profil(r, h), z, ep, c, mat, n=m.echelle(8, 6, 4))
    for s in (-1, 1):
        x = s * 9.336
        tour(
            m,
            (x, 0, 136.113),
            [
                (-0.77, 1.043),
                (1.356, 1.046),
                (1.542, 0.971),
                (1.949, 0.779),
                (2.116, 0.692),
                (11.733, 0.561),
                (11.942, 0.816),
                (12.47, 1.061),
                (12.95, 1.062),
            ],
            "929eaa",
            FER,
            m.echelle(24, 14, 9),
        )
        m.bloc((x, 12.878, 136.3), (2.761, 0.677, 2.277), BLEU, FER)
        m.bloc((x, 13.191, 136.4), (3.119, 0.292, 2.362), ETAIN, FER)
        if m.lisible:
            for y, q in ((0.414, 1.053), (1.422, 1.047), (2.18, 0.717), (11.86, 0.82), (12.521, 1.064)):
                cercle(m, (x, y, 136.114), q, 0.067, BRONZE, LAITON, 18, frontal=False)
            x = 11.888 * s
            m.disque(x, 19.92, 136.338, 1.64, BLEU, FER, 24, 0.23)
            anneau(m, (x, 19.92, 136.517), 1.489, 0.174, 0.133, ETAIN, FER, 24)
            for i in range(6):
                palmette(m, (x, 19.92, 136.472), 1.29, 0.625, 0.102, i * tau / 6, PERLE, FER)
            cabochon(m, (x, 19.92, 136.712), 0.292, BRONZE, LAITON)
        for a, b, w, q, c in ((13.249, 10.64, 1.866, 0.163, BLEU), (13.671, 15.16, 1.398, 0.308, ETAIN)):
            m.bloc((s * a, b / 2, 136.302), (w, b, q), c, FER)
    m.bloc((0, 23.849, 133.721), (31.2, 1.074, 6.707), BLEU, FER)
    m.bloc((0, 24.38, 133.721), (32.094, 0.364, 7.306), PERLE, GRÈS)
    m.bloc((0, 23.218, 133.721), (30.649, 0.269, 6.284), ETAIN, FER)
    if m.lisible:
        for i in range(-15, 16):
            m.bloc((i * 0.958, 23.749, 137.002), (0.498, 0.816, 0.494), ETAIN, FER)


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
    for j in range(4):
        z = 98.75 + j * 9.18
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
                with m.repere(12.997 * s, 0, z + 4.59, s * pi / 2):
                    m.bloc((0, 9.524, 0), (5.63, 16.393, 0.335), NUIT, FER)
                    for k in (-1, 1):
                        m.bloc((k * 1.856, 8.678, 0.214), (0.423, 11.029, 0.257), ANTHRACITE, FER)
                        m.bloc((k * 1.856, 8.679, 0.364), (0.054, 10.773, 0.081), "346788", ÉMAIL)
                    m.disque(0, 16.035, 0.328, 0.666, NUIT, FER, 16, 0.47)
                    anneau(m, (0, 16.032, 0.539), 0.59, 0.086, 0.056, BLEU, FER)
                    m.disque(0, 16.036, 0.581, 0.411, "162139", ÉMAIL, 16, 0.168)

    x = 7.513 * s
    for h, w, d, c in (
        (0.034, 0.414, 0.326, ANTHRACITE),
        (0.168, 0.389, 0.072, BLEU),
        (0.887, 0.359, 0.081, ETAIN),
        (0.985, 0.473, 0.132, NUIT),
        (1.073, 0.434, 0.057, ETAIN),
    ):
        chanfrein(m, (x, h, 112.106), (w, d, 34.934), c, FER, 2, min(0.026, d * 0.21))
    for j in range(9):
        z = 94.956 + j * 4.277
        chanfrein(m, (x, 0.486, z), (0.522, 1.412, 0.521), BLEU, FER, 1, 0.053)
        m.bloc((x, 1.161, z), (0.617, 0.169, 0.619), NUIT, FER)
        if m.lisible:
            m.bloc((x, 1.253, z), (0.486, 0.066, 0.489), ETAIN, FER)
            if m.pres:
                m.disque(x, 0.604, z + 0.25, 0.13, BRONZE, LAITON, 10, 0.09)
        if not m.lisible or j == 8:
            continue
        for k in range(1, 9):
            zz = z + k * 4.277 / 9
            m.bloc((x, 0.533, zz), (0.172, 0.74, 0.184), ANTHRACITE, FER)
            if m.pres:
                m.bloc((x, 0.289, zz), (0.237, 0.186, 0.223), FER_NOIR, FER)
                m.bloc((x, 0.756, zz), (0.224, 0.164, 0.225), BLEU, FER)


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
        courtine(m, s * 30.801, 24.836, 133.417, 7.246, 25.674, "Palais/Tenture/" + str(s))
        courtine(m, s * 17.134, 23.742, 135.067, 4.27, 24.852, "Palais/Autour/" + str(s))
        courtine(m, s * 22.416, 24.336, 135.381, 4.932, 25.336, "Palais/Pendantes/" + str(s))
    ogive_du_palais(m)
    debut = len(m.sommets)
    with m.repere(y=-0.162, z=144.131):
        arbre_du_parvis(m)
    proportionner(m, debut, (1.54, 1.395, 1.195), (0, -0.162, 144.131))
