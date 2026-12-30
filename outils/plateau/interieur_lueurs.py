"""Lueurs, ciergerie et atelier de lanternes. La grande suspension se lit dans les deux sens depuis la rue."""

from math import cos, sin, pi, tau
from maillage import BOIS, LAITON, ÉMAIL, ÉTOFFE, PATE, LAMPE, melange
from profils import tour, cercle
from logis_tilleul import Logis
from mobilier_interieur import CHENE, NOYER, BRONZE, OR, cierge, pietement, carpette, parchemin
from orfevrerie_logis import verre, astre, croissant
from charpente_logis import suspension
from objets_logis import linge, futaille, sac
from hotellerie import comptoir, installer, tabouret
from plantes_logis import pot

SUIE = "3c3133"
BRUN = "683c28"
RUBIS = "923e3d"
BLEU = "29656a"
OCRE = "c68038"
FIL = "ede0c5"
CIRES = ("fbe79d", "f6c55c", "a84436", "476e78", "ecd9b1", "d8803a")
TEINTES = ("eca353", "cb5038", "429699", "ffd891")


def verrine(m, k):
    verre(m, TEINTES[k], BRONZE if k % 2 else OR, 0.493 if k % 2 else 0.382)


def aile(m, gauche, taille, ton):
    """Chaque fer de la suspension reçoit un pétale plissé et deux filets."""
    n = 12
    a = b = None
    for i in range(n + 1):
        v = i / n
        q = 0.024 + sin(pi * v) ** 0.638 * 0.126
        x = taille * v
        h = taille * (0.348 * sin(pi * v) + 0.321 * v)
        c = (x, h - 0.076 * sin(pi * v), q * gauche)
        d = (x, h, 0.0)
        if i:
            m.face([a, c, d, b], melange(ton, 0.891 + 0.244 * cos(v * 5)), ÉMAIL)
            m.fut(a, c, 0.009, 0.009, OR, LAITON, 6)
            if gauche > 0:
                m.fut(b, d, 0.011, 0.01, BRONZE, LAITON, 7)
        a, b = c, d


def astrolabe(m):
    """Nervure de cuivre montée sur trois arceaux, motifs de demi-lune et fleurs d'émail."""
    tour(
        m,
        (0, 0, 0),
        [
            (-0.41, 0.039),
            (-0.376, 0.093),
            (-0.31, 0.111),
            (-0.173, 0.167),
            (-0.064, 0.132),
            (0.051, 0.164),
            (0.136, 0.071),
            (0.753, 0.043),
            (0.795, 0.078),
            (0.887, 0.045),
        ],
        BRONZE,
        LAITON,
        22,
        boucher=True,
    )
    for j in range(2):
        r = 0.741 + j * 0.306
        y = -0.323 + j * 0.536
        for t in (y - 0.047, y + 0.047):
            cercle(m, (0, t, 0), r, 0.019, BRONZE, LAITON, 64, frontal=False)
        for i in range(12):
            a = tau * (i + 0.5 * j) / 12
            with m.repere(a=a):
                m.courbe(
                    [
                        (0.0, 0.364, 0.051),
                        (0.0, 0.103, 0.188),
                        (0.0, y + 0.031, 0.341),
                        (0.0, y + 0.107, r * 0.785),
                        (0.0, y, r),
                    ],
                    0.018,
                    BRONZE,
                    LAITON,
                    7,
                )
                for k in (-1, 1):
                    m.fut(
                        (0.0, y + 0.052 * k, r - 0.032),
                        (0.0, y - 0.052 * k, r + 0.037),
                        0.017,
                        0.017,
                        OR,
                        LAITON,
                        6,
                    )
                m.boule((0, y, r), (0.063, 0.081, 0.061), TEINTES[(i + j) % 4], ÉMAIL, 10, 5)
                if i % 2 == 0:
                    with m.repere(z=r * 0.516, y=y + 0.036, a=pi * 0.5):
                        for side in (-1, 1):
                            aile(m, side, 0.481 + j * 0.172, BLEU if j else RUBIS)
                if not j and i % 3 == 0:
                    with m.repere(0, y - 0.198, r):
                        croissant(m, 0.116, ton=OR, n=22)
    for i in range(8):
        with m.repere(a=tau * i / 8):
            m.courbe(
                [(0.0, 0.836, 0.044), (0.0, 0.592, 0.142), (0.0, 0.318, 0.633), (0.0, 0.242, 1.043)],
                0.016,
                OR,
                LAITON,
                6,
            )


def soleil(m):
    """Disque d'étain et de verre bleu qui renvoie la lumière sous la verrière."""
    m.couronne(0, 0, 0, 1.891, 0.126, SUIE, BOIS, 48)
    m.couronne(0, -0.076, 0, 1.765, 0.075, BLEU, ÉMAIL, 48)
    for t, ep in [(1.801, 0.049), (1.736, 0.021), (0.97, 0.027), (0.697, 0.016)]:
        cercle(m, (0, -0.119, 0), t, ep, OR, LAITON, 64, frontal=False)
    for i in range(24):
        with m.repere(a=tau * i / 24):
            m.face(
                [(-0.117, -0.127, 0.799), (0, -0.127, 1.626 if i % 2 else 1.343), (0.117, -0.127, 0.799)],
                "ddaf54",
                LAITON,
            )
            m.boule(
                (0, -0.117, 1.498 if not i % 2 else 1.689), (0.035, 0.059, 0.046), TEINTES[i % 4], LAMPE, 9, 5
            )


def lustre(d):
    x, z = -0.879, -5.013
    m = d.lot("Cables", "Suspensions")
    d.serie("Soleil", (x, 7.805, z), 0, soleil)
    d.serie("Arabesque", (x, 4.981, z), 0.0, astrolabe)
    with m.repere(x, 0, z):
        m.fut((0, 5.762, 0), (0, 7.849, 0), 0.052, 0.049, BRONZE, LAITON, 12)
        for i in range(6):
            with m.repere(a=tau * i / 6 + pi * 0.08333):
                m.fut((0, 5.243, 1.045), (0, 7.745, 1.702), 0.011, 0.011, OR, LAITON, 6)
        for i in range(11):
            a = tau * i / 11
            t = 5.84 + i * 0.157
            with m.repere(a=a):
                m.courbe(
                    [(0.0, t - 0.143, 0.027), (0.0, t - 0.176, 0.092), (0.0, t + 0.061, 0.261), (0.0, t, 0.428)],
                    0.014,
                    OR,
                    LAITON,
                    7,
                )
                m.boule((0, t - 0.08, 0.413), (0.053, 0.133, 0.067), TEINTES[i % 4], LAMPE, 11, 6)
    for k in range(2):
        r = 0.741 + 0.306 * k
        for i in range(12):
            a = tau * (i + 0.5 * k) / 12
            dx, dz = x - sin(a) * r, z + cos(a) * r
            t = 3.817 + k * 0.921 + 0.372 * sin(a * 3 + 1.57 * k)
            j = (i + k * 2) % 4
            d.serie("Verrine" + str(j), (dx, t, dz), a, verrine, j)
            sommet = t + (0.493 if j % 2 else 0.382) * 0.444
            m.fut((dx, sommet, dz), (dx, 4.658 + k * 0.536, dz), 0.007, 0.007, BRONZE, LAITON, 6)
            for y in (sommet + 0.067, sommet + 0.142):
                m.boule((dx, y, dz), (0.025, 0.039, 0.025), OR, LAITON, 7, 5)
    # Une chaîne de lumière descend assez bas pour être visible dès le seuil.
    for i in range(4):
        t = 4.347 - 0.491 * i
        d.serie("Verrine" + str(i), (x, t, z), i * 0.453, verrine, i)
    m.fut((x, 2.899, z), (x, 4.744, z), 0.012, 0.013, OR, LAITON, 8)
    for y, c, r, f in [
        (2.705, "ffc672", 5.121, 2.127),
        (4.735, "efbb81", 5.847, 2.175),
        (6.453, "80c5df", 5.578, 2.117),
    ]:
        d.lumiere((x, y, z), c, r, f, 0.318 if y < 3 else 0.0)


def boule_cire(m, coloris, taille=0.123):
    """Cierge tourné, fleur de cire, mèche de coton."""
    r = taille
    tour(
        m,
        (0, 0.0, 0),
        [(0, 0.8 * r), (0.283 * r, r), (0.817 * r, 0.871 * r), (0.942 * r, 0.521 * r), (0.913 * r, 0.117 * r)],
        coloris,
        PATE,
        16,
        boucher=True,
    )
    for i in range(9):
        with m.repere(a=tau * i / 9):
            m.boule(
                (0, 0.681 * r, r * 0.654), (0.308 * r, 0.325 * r, 0.351 * r), melange(coloris, 1.084), PATE, 8, 4
            )
    m.fut((0, 0.89 * r, 0), (0.016, 1.165 * r, 0), 0.004, 0.003, SUIE, BOIS, 5)


def tablette(m, k):
    """Compositions de cire et de faïence. Étiquette émaillée à l'avant de chaque niche."""
    m.taille_douce((0, 0.211, 0), (1.576, 0.422, 0.634), NOYER, BOIS, coupe=0.033)
    for i in (-1, 1):
        m.taille_douce((i * 0.371, 0.216, 0.318), (0.719, 0.358, 0.048), CHENE, BOIS, coupe=0.011)
        m.disque(i * 0.371, 0.216, 0.361, 0.026, OR, LAITON, 9, 0.044)
        m.bloc((i * 0.741, 0.839, -0.191), (0.126, 1.267, 0.237), BRUN, BOIS)
        m.boule((i * 0.741, 1.491, -0.191), (0.081, 0.109, 0.081), BRONZE, LAITON, 9, 5)
    for i in range(3):
        y = 0.481 + 0.383 * i
        z = 0.126 - 0.113 * i
        m.taille_douce((0, y - 0.046, z), (1.606, 0.092, 0.55), CHENE, BOIS, coupe=0.013)
        m.bloc((0, y - 0.033, z + 0.277), (1.555, 0.012, 0.014), BRONZE, LAITON)
        for p in range(-2, 3):
            c = CIRES[(p + 3 * i + k) % 6]
            u = p * 0.284
            with m.repere(u, y, z):
                if (i + k) % 3 == 0:
                    boule_cire(m, c, 0.118)
                elif (i + k) % 3 == 1:
                    for e in (-1, 1):
                        cierge(
                            m, 0.053 * e, 0, 0.036 * e, 0.176 + 0.038 * e, 0.039, allume=False, cire=c, luxe=0
                        )
                else:
                    cierge(
                        m,
                        0,
                        0,
                        0,
                        0.236 + 0.06 * sin(p * 1.6),
                        0.071,
                        allume=i == 2 and p % 2 == 0,
                        cire=c,
                        luxe=1,
                    )
                    cercle(m, (0, 0.067, 0), 0.073, 0.007, OR, LAITON, n=14, frontal=False, pans=4)
                m.bloc((0, -0.054, 0.284), (0.156, 0.065, 0.014), FIL, ÉMAIL)
                m.bloc((0.018, -0.054, 0.294), (0.07, 0.012, 0.006), c, ÉMAIL)
                m.disque(-0.044, -0.054, 0.299, 0.019, BRONZE, LAITON, 8, 0.014)


def commande(m):
    comptoir(m, 3.713, haut=0.974, caissons=4, teinte=BLEU)
    with m.repere(0, 0.978, 0):
        parchemin(m, 0, 0, 0.062, 0.371, 0.342, ouvert=True, teinte="743934")
        for i in range(4):
            x = -1.52 + 0.307 * i
            with m.repere(x, 0, 0.137 * sin(i * 3.97)):
                boule_cire(m, CIRES[i], 0.143)
                if i == 3:
                    m.boule((0.014, 0.206, 0), (0.022, 0.079, 0.023), "ffe6a7", LAMPE, 8, 4)
        for i, x in enumerate((0.586, 0.882, 1.212, 1.526)):
            cierge(
                m,
                x,
                0,
                0.13 * cos(i * 4.4),
                0.287 + 0.109 * sin(i * 2.7),
                0.083,
                allume=i != 1,
                cire=CIRES[5 - i],
            )


def fleurs(m):
    """Lampe en corolle d'émail. Pied cannelé, verres de teintes chaudes."""
    tour(
        m,
        (0, 0, 0),
        [
            (0, 0.357),
            (0.057, 0.357),
            (0.092, 0.283),
            (0.163, 0.19),
            (0.249, 0.134),
            (0.314, 0.145),
            (0.379, 0.071),
            (1.452, 0.051),
            (1.51, 0.112),
            (1.596, 0.134),
        ],
        BRONZE,
        LAITON,
        18,
        boucher=True,
    )
    for i in range(8):
        with m.repere(a=tau * i / 8):
            m.fut((0, 0.417, 0.071), (0, 1.448, 0.061), 0.011, 0.009, OR, LAITON, 6)
            with m.repere(y=1.623, a=pi * 0.5):
                for e in (-1, 1):
                    aile(m, e, 0.414, RUBIS if i % 2 else OCRE)
    m.boule((0, 1.786, 0), (0.212, 0.364, 0.212), "ffe1a3", LAMPE, 19, 10)
    cercle(m, (0, 1.621, 0), 0.211, 0.022, OR, LAITON, 26, frontal=False)


def tissage(m):
    """Tréteau de coton, fils et ciseaux en laiton. La ficelle se déroule à travers son peigne."""
    pietement(m, 2.638, 1.023, 0.848, teinte=CHENE)
    with m.repere(y=0.848):
        for i in range(5):
            x = -0.977 + i * 0.296
            tour(
                m,
                (x, 0.0, -0.196),
                [(0, 0.118), (0.031, 0.118), (0.038, 0.041), (0.361, 0.041), (0.371, 0.121), (0.397, 0.119)],
                NOYER,
                BOIS,
                14,
                boucher=True,
            )
            for k in range(12):
                m.couronne(
                    x,
                    0.053 + k * 0.027,
                    -0.196,
                    0.094 + 0.009 * sin(k * 2),
                    0.027,
                    melange(FIL, 1 + 0.059 * sin(k * 5)),
                    ÉTOFFE,
                    15,
                )
            m.courbe(
                [
                    (x + 0.097, 0.108 + i * 0.047, -0.196),
                    (x + 0.133, 0.076, 0.044),
                    (0.184 + i * 0.056, 0.015, 0.189),
                    (0.829, 0.026, 0.267),
                ],
                0.006,
                FIL,
                ÉTOFFE,
                5,
            )
            m.bloc((0.16 + i * 0.056, 0.057, 0.187), (0.011, 0.099, 0.039), BRONZE, LAITON)
        for k in (-1, 1):
            cercle(m, (0.87, 0.022, -0.178 + 0.05 * k), 0.042, 0.009, OR, LAITON, 14, frontal=False)
            m.fut(
                (0.832, 0.024, -0.178 + 0.05 * k),
                (0.621, 0.025, -0.178 - 0.039 * k),
                0.019,
                0.005,
                "b3adaa",
                LAITON,
                6,
            )
            m.bloc((1.087, 0.024, 0.219 + 0.024 * k), (0.32, 0.021, 0.047), BRUN, BOIS)
        m.couronne(0.779, 0.037, -0.18, 0.022, 0.035, OR, LAITON, 10)


def trempage(m):
    """Couronne de mèches sur une cuve de cuivre ouverte. Les bains successifs épaississent la mèche."""
    tour(
        m,
        (0, 0, 0),
        [
            (0, 0.481),
            (0.117, 0.599),
            (0.156, 0.626),
            (0.225, 0.593),
            (0.784, 0.647),
            (0.811, 0.69),
            (0.868, 0.691),
            (0.893, 0.662),
            (0.873, 0.618),
            (0.496, 0.561),
        ],
        "ad5f32",
        LAITON,
        32,
    )
    for h, r in [(0.148, 0.625), (0.737, 0.649), (0.864, 0.684)]:
        cercle(m, (0, h, 0), r, 0.022, BRONZE, LAITON, 32, frontal=False)
    m.couronne(0, 0.592, 0, 0.626, 0.034, "f7c456", PATE, 32)
    m.fut((0, 0.027, 0), (0, 2.771, 0), 0.059, 0.063, NOYER, BOIS, 12)
    tour(
        m,
        (0, 2.457, 0),
        [(-0.227, 0.091), (-0.109, 0.121), (-0.082, 0.182), (0.022, 0.206), (0.136, 0.082)],
        BRONZE,
        LAITON,
        16,
        boucher=True,
    )
    for i in range(12):
        with m.repere(a=tau * i / 12):
            m.taille_douce((0, 2.426, 0.571), (0.069, 0.079, 0.976), CHENE, BOIS, coupe=0.008)
            m.bloc((0, 2.372, 1.028), (0.379, 0.044, 0.059), BRONZE, LAITON)
            for j in range(4):
                x = (j - 1.5) * 0.094
                t = 1.48 + 0.19 * sin(i * 1.17 + j * 0.546)
                r = 0.018 + 0.019 * (1.0 + cos(i * 0.482)) * 0.5
                m.fut((x, t, 1.029), (x, 2.379, 1.029), 0.006, 0.005, FIL, ÉTOFFE, 6)
                tour(
                    m,
                    (x, t, 1.029),
                    [
                        (0, 0.71 * r),
                        (0.021, r),
                        (0.156, r),
                        (0.322, 0.91 * r),
                        (0.379, 0.543 * r),
                        (0.398, 0.006),
                    ],
                    CIRES[i // 2],
                    PATE,
                    8,
                    boucher=True,
                )
                m.boule((x, t - 0.006, 1.029), (0.009, 0.027, 0.009), CIRES[i // 2], PATE, 6, 4)
    cercle(m, (0, 2.422, 0), 0.672, 0.018, BRONZE, LAITON, 24, frontal=False)
    m.boule((0, 2.786, 0), (0.083, 0.136, 0.083), OR, LAITON, 14, 5)


def provisions(m):
    """Miel et cire en rayons. Deux plateaux de cadres sortis de leur caisse."""
    pietement(m, 2.47, 0.911, 0.865)
    for k in range(2):
        with m.repere((k - 0.5) * 1.184, 0.865, 0.0, a=0.071 - 0.136 * k):
            m.bloc((0, 0.018, 0), (1.026, 0.036, 0.724), "9d764d", BOIS)
            for s in (-1, 1):
                m.bloc((0.507 * s, 0.062, 0), (0.041, 0.136, 0.729), CHENE, BOIS)
                m.bloc((0, 0.063, 0.364 * s), (1.039, 0.137, 0.039), CHENE, BOIS)
            for j in range(6):
                for i in range(8):
                    x = -0.431 + i * 0.112 + 0.056 * (j % 2)
                    z = -0.239 + 0.096 * j
                    if k and (i + 2 * j) % 7 == 1:
                        continue
                    m.couronne(
                        x,
                        0.063,
                        z,
                        0.063,
                        0.05 + 0.017 * sin(i * 3.47),
                        melange(CIRES[k], 0.963 + 0.09 * cos(j * 4.43 + i)),
                        PATE,
                        6,
                    )
                    m.couronne(
                        x, 0.087 + 0.008 * sin(i * 3.47), z, 0.048, 0.009, "eb9d36" if k else "dc8523", ÉMAIL, 6
                    )


def portique(d, x, z, haut):
    m = d.lot("PorteFers", "Charpente")
    y = 3.108 if haut else 0
    h = 4.895 if haut else 2.826
    with m.repere(x, y, z):
        tour(
            m,
            (0, 0, 0),
            [
                (0, 0.188),
                (0.016, 0.197),
                (0.176, 0.18),
                (0.337, 0.162),
                (0.429, 0.139),
                (0.481, 0.151),
                (0.517, 0.11),
                (h - 0.758, 0.102),
                (h - 0.681, 0.126),
                (h - 0.44, 0.151),
                (h - 0.205, 0.223),
                (h, 0.229),
            ],
            NOYER,
            BOIS,
            12,
        )
        for v, r in [(0.363, 0.157), (0.485, 0.149), (h - 0.693, 0.134), (h - 0.218, 0.212)]:
            cercle(m, (0, v, 0), r, 0.022, BRONZE, LAITON, 16, frontal=False)
        for a in range(4):
            with m.repere(a=a * pi * 0.5):
                m.poutre((0, h - 1.023, 0.021), (0, h - 0.096, 0.79), 0.102, CHENE, BOIS)
                m.poutre((0, h - 0.757, 0.174), (0, h - 0.197, 0.37), 0.043, OR, LAITON)
    d.pilier(x, z, 0.176, h, y=y)


def devantures(s):
    d = s.d
    m = d.lot("Foulards", "Tapis")
    carpette(m, -0.774, 0.013, -5.074, 2.456, 7.598, RUBIS, "e4b664", False)
    for x, z, a in [(-3.49, -4.923, -pi / 2), (2.292, -4.932, pi / 2)]:
        if x < 0:
            installer(d, "Comptoir", (x, 0, z), a, (3.714, 1.017, 0.972), commande)
            d.lumiere((x + 0.073, 1.572, z - 1.141), "ffaf5e", 3.744, 1.35, 0.963)
        else:
            for j in range(3):
                t = z + (j - 1) * 1.718
                installer(d, "Ensemble" + str(j), (x, 0, t), a, (1.623, 1.56, 0.892), tablette, j)
            d.lumiere((2.118, 1.672, z - 1.756), "f8ba79", 4.051, 1.313, 0.546)
    for x in (-2.331, 0.569):
        for z in (-6.494, -3.509):
            portique(d, x, z, False)
            portique(d, x, z, True)
    for k, (x, z) in enumerate([(-4.382, -0.943), (2.472, -1.194), (2.495, -10.212), (-4.307, -10.375)]):
        installer(d, "Tulipe", (x, 0, z), k * 0.52, (0.736, 1.967, 0.736), fleurs)
        d.lumiere((x, 1.932, z), "ffcf81", 3.89, 1.057, 0.278)
    for x in (2.183, -3.603):
        installer(
            d, "Ensemble" + str(int(x > 0)), (x, 0.0, -11.772), 0, (1.623, 1.53, 0.843), tablette, int(x > 0)
        )
    for x, z in [(-0.91, -2.083), (0.368, -10.852), (-2.831, -10.867)]:
        suspension(d, x, z, 2.458, 2.798, taille=0.308, niveau=0.937, rayon=3.731)
    for x, z in [(-3.446, -1.74), (0.7, -11.387)]:
        pot(d, x, z, choix=2)
    d.repere("Commande", -2.142, -4.744)
    d.repere("Verrines", 1.24, -4.154)
    s.vue("accueil", -0.119, -1.294, (-1.237, 2.16, -5.939), 71)
    s.vue("cires", 0.965, -3.846, (2.354, 0.864, -5.313), 63)
    s.vue("caisse", -0.991, -5.746, (-3.521, 0.983, -5.492), 59)
    s.vue("gouttes", -0.564, -6.857, (-0.84, 4.421, -4.996), 74)
    s.vue("contrechamp", -1.164, -7.621, (-0.96, 2.214, -2.984), 65)
    s.vue("vers_arriere", 1.493, -7.648, (-0.521, 1.25, -11.893), 60)
    s.vue("vitrine", -2.373, -0.813, (-1.97, 1.441, 3.892), 51)


def atelier(s):
    d, h = s.d, s.etage

    def poser(nom, x, z, a, taille, f, *args):
        installer(d, nom, (x, h, z), a, taille, f, *args)

    poser("Bain", -3.641, -1.582, 0, (2.12, 2.76, 2.12), trempage)
    poser("Rayons", 0.861, -0.916, pi, (2.469, 0.997, 0.922), provisions)
    poser("Meches", -0.361, -11.748, 0, (2.647, 1.26, 1.011), tissage)
    poser("Tabouret", -1.038, -10.823, 0.41, (0.539, 0.74, 0.539), tabouret)
    for j, (x, z) in enumerate([(-4.289, -11.728), (-4.261, -10.786), (2.441, -11.672)]):
        poser("Fut", x, z, 0.074 * j, (0.724, 1.072, 0.724), futaille)
        if j == 0:
            d.serie("Serviettes", (x, h + 1.068, z), 0.38, linge, 0.56, 0.446, 3)
    for x, z in [(-3.463, -11.477), (-3.576, -10.818)]:
        poser("CireBrute", x, z, x, (0.6, 0.774, 0.595), sac)
    for x, z, i in [(-4.45, -6.537, 1), (2.517, -6.496, 0), (2.52, -1.783, 2)]:
        pot(d, x, z, y=h, choix=i)
    # Paires d'arceaux et solives teintées en aplomb des montants de la galerie.
    m = d.lot("PorteFers", "Charpente")
    for z in (-6.494, -3.509):
        with m.repere(-0.881, h, z):
            m.bloc((0, 4.598, 0.0), (8.192, 0.264, 0.217), NOYER, BOIS)
            m.bloc((0, 4.461, 0.0), (8.2, 0.047, 0.232), BRONZE, LAITON)
            for x in (-1.432, 1.43):
                m.poutre((x, 3.142, 0), (x * 2.345, 4.579, 0), 0.106, CHENE, BOIS)
            for k in (-1, 1):
                with m.repere(k * 2.652, 4.006, 0.0):
                    m.disque(0, 0, 0, 0.38, BLEU, ÉMAIL, 24, 0.094)
                    for a in (0.0, pi):
                        with m.repere(z=0.053 * cos(a), a=a):
                            astre(m, 0.304, OR, n=7)
            for x in (-2.655, 2.645):
                m.fut((x, 4.456, 0), (x, 4.372, 0), 0.027, 0.023, OR, LAITON, 8)
    for x, z in [(-0.884, -11.257), (-3.521, -2.062), (1.251, -1.44), (-3.412, -7.303), (1.691, -7.572)]:
        suspension(d, x, z, 6.273, 7.819, taille=0.446, niveau=2.171, rayon=5.426)
    for x, z in [(-1.11, -11.17), (0.043, -1.573)]:
        d.lumiere((x, 5.86, z), "b2d8e1", 5.092, 1.471)
    d.repere("Mèches", -0.036, -10.455, h)
    d.repere("Lustre", -2.881, -5.323, h)
    d.repere("Cire", -0.474, -1.831, h)
    s.vue("lumiere", 1.779, -4.711, (-0.855, 4.946, -5.138), 74, haut=True)
    s.vue("croissants", -3.63, -3.428, (2.166, 5.324, -5.926), 69, haut=True)
    s.vue("atelier", 1.314, -7.546, (-0.941, 5.114, -4.697), 68, haut=True)
    s.vue("lustre", -0.634, -7.596, (-0.798, 5.007, -5.148), 78, haut=True)
    s.vue("trempage", -3.639, -4.014, (-3.649, 4.581, -1.589), 62, haut=True)
    s.vue("bain", -0.694, -1.723, (-3.668, 4.623, -1.539), 63, haut=True)
    s.vue("rayons", 0.581, -2.696, (1.213, 4.004, -0.941), 51, haut=True)
    s.vue("tissage", 0.011, -10.491, (-0.486, 4.065, -11.736), 61, haut=True)
    s.vue("galerie", 1.634, -2.722, (-2.14, 4.162, -7.039), 67, haut=True)
    s.vue("pignon", -3.317, -6.824, (-1.165, 5.55, -0.075), 63, haut=True)


def parure(d):
    """Frise du métier sous les deux pentes. Un rythme distinct de chaque côté de la galerie."""
    m = d.lot("GalerieDesCires", "Suspensions")
    # Les jouées latérales sous le toit au-dessus des petits carreaux.
    for s, x in [(-1, -4.951), (1, 3.102)]:
        with m.repere(x, 0, -6.356, s * pi * 0.5):
            for y, e, c in [
                (4.997, 0.037, CHENE),
                (5.071, 0.102, NOYER),
                (5.178, 0.021, BRONZE),
                (7.203, 0.142, CHENE),
                (7.308, 0.061, OR),
            ]:
                m.bloc((0, y, 0.031), (11.981, e, 0.138), c, LAITON if c in (OR, BRONZE) else BOIS)
            for k in range(-2, 3):
                t = k * 2.502
                with m.repere(t, 0, 0.104):
                    for j in (-1, 1):
                        m.taille_douce(
                            (j * 1.028, 6.135, -0.025), (0.089, 2.073, 0.121), CHENE, BOIS, coupe=0.012
                        )
                        m.poutre((j * 1.008, 6.249, 0.003), (j * 0.233, 7.136, 0.003), 0.055, BRONZE, LAITON)
                    accent = (BLEU, BRUN, RUBIS)[(s + k) % 3]
                    m.fut((-0.667, 6.976, 0.037), (0.667, 6.976, 0.037), 0.031, 0.031, BRONZE, LAITON, 9)
                    # Oriflammes festonnées à rayures et broderie centrale.
                    for i in range(24):
                        u = (i - 11.5) / 24
                        h = 1.069 + 0.294 * (1 - 2 * abs(u)) + 0.028 * cos(21 * u)
                        b = 6.955 - h
                        t = 0.061 + 0.022 * cos(21 * u)
                        m.bloc(
                            (u, b + h * 0.5, t),
                            (0.042, h, 0.023),
                            melange(accent, 1 + 0.12 * cos(u * 21)),
                            ÉTOFFE,
                        )
                        m.bloc((u, b + 0.067, t + 0.014), (0.043, 0.027, 0.014), OR, ÉTOFFE)
                        if i in (0, 23):
                            m.bloc((u, b + 0.5 * h, t + 0.013), (0.042, h, 0.019), OCRE, ÉTOFFE)
                    with m.repere(0, 6.361, 0.115):
                        cercle(m, (0, 0, 0), 0.262, 0.009, OR, LAITON, 24)
                        if (k + s) % 2:
                            croissant(m, 0.195, ton=OR, n=22)
                        else:
                            astre(m, 0.21, OR, n=7)
                    m.fut((0, 5.126, 0.096), (0, 5.594, 0.096), 0.013, 0.011, OR, LAITON, 8)
                    m.boule((0, 5.501, 0.099), (0.058, 0.093, 0.058), BRONZE, LAITON, 10, 5)
            for i in (-1, 1):
                for j in (-1, 1):
                    u = i * 2.502 + 1.251 * j
                    m.poutre((u, 5.279, 0.127), (u, 7.964, 1.411), 0.109, NOYER, BOIS)
                    m.poutre((u, 5.187, 0.0), (u, 7.91, 0.068), 0.134, CHENE, BOIS)
    # Les bougies courtes finies sont laissées par bouquets sur deux tringles sèches.
    for x, z, a in [(-4.107, -11.927, 0.0), (0.982, -0.557, pi)]:
        with m.repere(x, 5.536, z, a):
            m.fut((-1.056, 0, 0), (1.056, 0, 0), 0.033, 0.033, CHENE, BOIS, 10)
            for k in (-1, 1):
                m.fut((0.867 * k, 0.018, 0), (0.867 * k, 2.388, 0), 0.011, 0.011, BRONZE, LAITON, 7)
            for i in range(15):
                u = (i - 7) * 0.118
                v = -0.51 + 0.119 * cos(i * 2.178)
                m.fut((u, v, 0), (u, 0.026, 0), 0.005, 0.005, FIL, ÉTOFFE, 6)
                m.fut((u, v - 0.105, 0), (u, v + 0.116, 0), 0.039, 0.028, CIRES[i % 6], PATE, 9)
                m.couronne(u, v - 0.063, 0, 0.04, 0.031, "e9c078", ÉTOFFE, 9)
    for x, z, a in [(1.374, -1.108, 0.27), (-1.982, -11.863, 0.14)]:
        with m.repere(x, 0, z, a):
            m.taille_douce((0, 0.027, 0), (0.58, 0.051, 0.445), CHENE, BOIS, coupe=0.013)
            for i in (-1, 0, 1):
                cierge(
                    m,
                    0.17 * i,
                    0.055,
                    0.091 * cos(i * 2),
                    0.612 + 0.22 * sin(i * 1.5242 + z),
                    0.073,
                    cire=CIRES[3 + i],
                    allume=True,
                )
        d.bloc((x, 0.391, z), (0.68, 0.77, 0.514))
        d.lumiere((x, 0.865, z), "ffb97a", 2.937, 0.827, 0.563)


def construire(cle):
    s = Logis(cle)
    s.planchers(
        vide=(-2.33, 0.569, -6.494, -3.509), teinte=NOYER, sol_rez=("856849", "927052", "876747", "836347")
    )
    lustre(s.d)
    devantures(s)
    atelier(s)
    parure(s.d)
    return s.d
