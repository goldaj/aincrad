"""L'étage des peintres d'enseignes, de la planche nue à la potence peinte."""

from math import cos, sin, tau, pi
from maillage import BOIS, FER, LAITON, ÉMAIL, ÉTOFFE, melange
from mobilier_interieur import CHENE, NOYER, OR, BRONZE, carpette, coffre
from profils import tour, cercle
from enseignes import panneau, SARCELLE, VERMILLON
from maisons_sur_arcade import Maison, ETAGE, PLAFOND
from charpente_logis import suspension
from hotellerie import installer, tabouret
from plantes_logis import pot
from ceramiques import tablette

POTS = ("943c2f", "df912b", "155f79", "558154", "623467", "f8daa1", "423436")


def outillage(m):
    """Gouges de tailles graduées, équerre et maillet au droit du stock de bois."""
    for k in (-1, 1):
        m.taille_douce((k * 0.713, 0.964, 0), (0.106, 1.93, 0.137), NOYER, BOIS)
        m.bloc((k * 0.713, 0.116, 0), (0.143, 0.231, 0.691), CHENE, BOIS)
        m.poutre((k * 0.713, 0.139, 0.31), (k * 0.713, 0.581, 0.031), 0.067, CHENE, BOIS)
    m.bloc((0, 1.101, -0.072), (1.514, 1.619, 0.095), NOYER, BOIS)
    for i in range(-4, 5):
        m.bloc(
            (i * 0.154, 1.099, -0.003), (0.148, 1.537, 0.051), melange(CHENE, 0.984 + 0.064 * sin(i * 7)), BOIS
        )
    for y in (0.478, 1.252, 1.448, 1.821):
        m.bloc((0, y, 0.102), (1.523, 0.079, 0.186), NOYER, BOIS)
        for k in (-1, 1):
            m.disque(k * 0.693, y, 0.205, 0.027, OR, LAITON, 8, 0.029)
    for i in range(7):
        x = i * 0.187 - 0.56
        with m.repere(x, 1.042, 0.174):
            r = 0.026 + i * 0.004
            m.fut((0, -0.076, 0), (0, 0.369, 0), 0.014, r, "66686a", FER, 9)
            tour(
                m,
                (0, 0, 0),
                [(0, r), (0.028, 0.046), (0.091, 0.059), (0.18, 0.044), (0.191, 0.034), (0.23, 0.042)],
                NOYER if i % 2 else VERMILLON,
                BOIS,
                11,
            )
            m.couronne(0, 0.204, 0, 0.041, 0.046, BRONZE, LAITON, 11)
            m.poutre((0, -0.19 - 0.018 * i, 0), (0, 0.012, 0), r, "888987", FER, 0.019)
            m.bloc((0, -0.204 - 0.018 * i, 0), (1.63 * r, 0.053, 0.022), "b6b3ae", FER)
            m.bloc((0, 0.611, -0.147), (0.109, 0.192, 0.041), NOYER, BOIS)
            m.disque(0, 0.614, -0.114, r, "d6b682", LAITON, 6, 0.037)
    m.poutre((-0.511, 0.579, 0.157), (0.324, 0.579, 0.157), 0.074, CHENE, BOIS)
    m.taille_douce((0.348, 0.613, 0.153), (0.194, 0.274, 0.197), NOYER, BOIS)
    for k in (-1, 1):
        m.bloc((0.348, 0.611 + k * 0.123, 0.153), (0.207, 0.037, 0.209), BRONZE, LAITON)


def seau(m, ton, charge=0):
    tour(
        m,
        (0, 0, 0),
        [
            (0, 0.079),
            (0.015, 0.083),
            (0.143, 0.104),
            (0.152, 0.109),
            (0.161, 0.091),
            (0.15, 0.089),
            (0.087, 0.077),
        ],
        "ae734f",
        ÉMAIL,
        17,
    )
    m.couronne(0, 0.121, 0, 0.088, 0.013, ton, ÉMAIL, 17)
    cercle(m, (0, 0.151, 0), 0.105, 0.007, BRONZE, LAITON, 15, frontal=False)
    for i in range(3):
        with m.repere(a=tau * i / 3 + 0.128):
            m.courbe(
                [
                    (0, 0.155, 0.091),
                    (0, 0.164, 0.099),
                    (0, 0.149, 0.11),
                    (0.007, 0.125, 0.101),
                    (0.008, 0.099 - 0.017 * i, 0.098),
                ],
                0.0078,
                ton,
                ÉMAIL,
                6,
            )
    for i in range(charge):
        a = tau * i / charge
        h = 0.378 + 0.059 * cos(i * 4.111)

        def p(t):
            r = 0.026 + t * 0.117
            return r * cos(a), 0.106 + h * t, r * sin(a)

        m.fut(p(0), p(0.837), 0.011, 0.016, CHENE, BOIS, 8)
        m.fut(p(0.824), p(0.924), 0.018, 0.024, BRONZE, LAITON, 8)
        m.fut(p(0.924), p(0.984), 0.022, 0.028, "d29355", ÉTOFFE, 9)
        m.fut(p(0.984), p(1.038), 0.028, 0.013, ton, ÉTOFFE, 9)


def couleur(m):
    tablette(m, 3.519, 2.528, [0.135, 0.66, 1.173, 1.698, 2.203], 0.898)
    for j in range(7):
        x = (j - 3) * 0.463
        for k, y in enumerate((0.66, 1.173, 1.698)):
            with m.repere(x, y, 0.059, 0.479 * k):
                ton = POTS[(k + j) % 7]
                tour(
                    m,
                    (0, 0, 0),
                    [(0, 0.133), (0.041, 0.15), (0.232, 0.165), (0.317, 0.139), (0.353, 0.119)],
                    ton,
                    ÉMAIL,
                    16,
                )
                m.couronne(0, 0.351, 0, 0.136, 0.047, CHENE, BOIS, 16)
                m.couronne(0, 0.389, 0, 0.055, 0.046, OR, LAITON, 9)
                m.couronne(0, 0.147, 0, 0.168, 0.093, "ecdbb8", ÉTOFFE, 16)
                m.disque(0, 0.151, 0.169, 0.034, ton, ÉMAIL, 8, 0.014)
        with m.repere(x, 2.203, 0.053):
            seau(m, POTS[j], 3 if j % 2 == 0 else 0)
    for j in range(4):
        with m.repere((j - 1.5) * 0.795, 0.137, 0):
            coffre(m, 0.729, 0.398, 0.563)


def chevalet(m, mode):
    for k in (-1, 1):
        m.poutre((k * 0.516, 0.018, 0.381), (k * 0.194, 2.118, -0.103), 0.096, CHENE, BOIS)

        m.disque(k * 0.23, 1.951, 0.026, 0.057, BRONZE, LAITON, 12, 0.028)
    m.bloc((0, 1.952, -0.082), (0.941, 0.132, 0.178), NOYER, BOIS)
    m.poutre((0, 1.978, -0.123), (0, 0, -0.489), 0.107, CHENE, BOIS)
    m.bloc((0, 0.93, 0.238), (1.816, 0.091, 0.515), NOYER, BOIS)
    m.bloc((0, 0.996, 0.449), (1.818, 0.065, 0.057), CHENE, BOIS)
    with m.repere(0, 1.349, 0.239):
        panneau(m, mode, POTS[mode])
    with m.repere(0.638, 0.977, 0.233):
        seau(m, POTS[mode], 2)


def etabli(m):
    for s in (-1, 1):
        for k in (-1, 1):
            m.taille_douce((s * 1.517, 0.427, k * 0.568), (0.236, 0.856, 0.208), NOYER, BOIS)
            m.bloc((s * 1.517, 0.126, k * 0.568), (0.254, 0.083, 0.237), BRONZE, LAITON)
        m.bloc((s * 1.513, 0.33, 0), (0.143, 0.218, 1.31), CHENE, BOIS)
    m.bloc((0, 0.342, 0), (3.093, 0.204, 0.156), NOYER, BOIS)
    m.taille_douce((0, 0.914, 0), (3.741, 0.199, 1.649), CHENE, BOIS)
    for i in range(7):
        with m.repere((i - 3) * 0.372, 1.015, -0.511):
            seau(m, POTS[i], (4, 0, 1, 1, 2, 0, 3)[i])
    # La palette reçoit les mêmes couleurs que les pots alignés au fond de la table.
    with m.repere(-1.219, 1.038, 0.248, -0.31):
        m.boule((0, 0.012, 0), (0.398, 0.036, 0.298), "be7f48", BOIS, 25, 6)
        for i, col in enumerate(POTS):
            a = tau * i / 8
            m.boule((0.272 * cos(a), 0.038, 0.187 * sin(a)), (0.062, 0.021, 0.051), col, ÉMAIL, 10, 5)
    m.bloc((0.149, 1.045, 0.279), (1.473, 0.053, 0.693), SARCELLE, BOIS)
    for t in range(14):
        a = tau * t / 14
        m.fut(
            (0.149 + 0.065 * cos(a), 1.076, 0.276 + 0.051 * sin(a)),
            (0.149 + 0.503 * cos(a), 1.076, 0.276 + 0.213 * sin(a)),
            0.013,
            0.028,
            POTS[1] if t % 2 else POTS[5],
            ÉTOFFE,
            7,
        )
    m.couronne(0.149, 1.082, 0.279, 0.136, 0.017, OR, LAITON, 24)
    for i in range(4):
        x = 1.09 + i * 0.122
        m.fut((x, 1.031, -0.04), (x + 0.046, 1.031, 0.465), 0.016, 0.021, NOYER, BOIS, 10)
        m.fut((x + 0.046, 1.031, 0.464), (x + 0.052, 1.031, 0.542), 0.028, 0.026, BRONZE, LAITON, 8)
        m.fut((x + 0.052, 1.031, 0.535), (x + 0.057, 1.03, 0.633), 0.026, 0.018, POTS[i], ÉTOFFE, 7)


def portique(m, n):
    # Modèles finis suspendus devant un revers clouté, avec place pour les examiner des deux côtés.
    for k in (-1, 1):
        m.bloc((1.283 * k, 0.117, 0), (0.323, 0.218, 0.923), NOYER, BOIS)
        m.taille_douce((1.283 * k, 1.598, 0), (0.172, 3.019, 0.159), CHENE, BOIS)
        m.poutre((1.291 * k, 2.351, 0), (0.689 * k, 2.993, 0), 0.126, NOYER, BOIS)
        m.poutre((1.291 * k, 0.834, 0), (1.291 * k, 0.138, 0.416), 0.123, NOYER, BOIS)
        m.poutre((1.291 * k, 0.834, 0), (1.291 * k, 0.138, -0.416), 0.123, NOYER, BOIS)
        for t in (1.317, 2.31, 2.773):
            m.bloc((1.283 * k, t, 0), (0.211, 0.075, 0.187), BRONZE, LAITON)
        for j in range(2):
            z = -0.05 + j * 0.1
            m.disque(k * 1.287, 3.059, z, 0.085, OR, LAITON, 10, 0.153)
    for y in (0.624, 1.681, 3.063):
        m.bloc((0, y, 0), (3.062, 0.137, 0.174), NOYER, BOIS)
    for j in range(2):
        y = 1.162 + j * 1.139
        for k in (-1, 1):
            m.fut(
                (k * 0.509, y + 0.296, 0),
                (k * 0.509, 1.694 if j == 0 else 3.03, 0),
                0.013,
                0.013,
                BRONZE,
                LAITON,
                7,
            )
            cercle(m, (k * 0.512, y + 0.33, 0), 0.055, 0.011, OR, LAITON, 12)
        with m.repere(0, y, 0):
            panneau(m, (j + n) % 4, POTS[(n * 3 + j) % 7])


def supports(m):
    for k in (-1, 1):
        m.bloc((k * 1.428, 1.183, 0), (0.133, 2.331, 0.648), NOYER, BOIS)
    for q in range(6):
        y = 0.351 + q * 0.378
        m.bloc((0, y, 0), (2.768, 0.072, 0.786), CHENE, BOIS)
        for i in range(2):
            l = 1.196 + 0.135 * sin(q + i * 13)
            for j in range(1 + (2 * q + i) % 3):
                m.taille_douce(
                    ((i - 0.5) * 1.375, 0.085 + y + 0.091 * j, 0),
                    (l, 0.085, 0.671),
                    melange(CHENE, 0.916 + 0.151 * cos(i + q * 7 + j)),
                    BOIS,
                    coupe=0.041,
                )


def couronne(m):
    for r in (1.682, 1.759):
        cercle(m, (0, 0, 0), r, 0.053, OR, LAITON, 48, frontal=False)
    for j in range(12):
        with m.repere(a=tau * j / 12):
            m.poutre((0, 0, 1.691), (0, -0.038, 0.292), 0.043, NOYER, BOIS)
            m.fut((0, 0, 1.717), (0, -0.288, 1.717), 0.019, 0.019, BRONZE, LAITON, 7)
            m.disque(0, -0.492, 1.717, 0.214, POTS[j % 7], ÉMAIL, 17, 0.079)
            cercle(m, (0, -0.492, 1.717), 0.211, 0.018, OR, LAITON, 18)
            for s in (-1, 1):
                m.disque(0, -0.492, 1.76 if s == 1 else 1.674, 0.119, "ffe7a7", ÉMAIL, 4, 0.024)
                m.disque(0, -0.492, 1.778 if s == 1 else 1.654, 0.045, POTS[(j + 1) % 7], ÉMAIL, 8, 0.021)
    m.couronne(0, 0.0, 0, 0.346, 0.131, NOYER, BOIS, 24)
    m.couronne(0, -0.078, 0, 0.307, 0.041, BRONZE, LAITON, 24)


def construire(cle):
    b = Maison(cle)
    d = b.d
    x, z, y = b.cx, b.cz, ETAGE
    m = d.lot("Atelier")
    installer(d, "Palette", (x, y, z), 0, (3.754, 1.527, 1.661), etabli)
    for i in (-1, 1):
        installer(d, "Tabouret", (x + 0.924 * i, y, z + 1.238), 0.218 * i, (0.543, 0.817, 0.552), tabouret)
        installer(d, "Nuancier", (x + 4.123 * i, y, z - 7.353), 0, (3.545, 2.562, 0.978), couleur)
        installer(d, "Planches", (x - 14.906, y, z + 2.271 * i), -pi / 2, (3.024, 2.39, 0.819), supports)
        installer(
            d, "Coffre", (x + 2.114 * i, y, z + 7.299), pi, (1.774, 0.701, 0.821), coffre, 1.747, 0.683, 0.817
        )
        for j in range(2):
            k = j * 2 + (i == 1)
            installer(
                d,
                "Modele" + str(k),
                (x + (-1 if j == 0 else 1) * 8.321, y, z + i * 2.176),
                0 if i < 0 else pi,
                (1.901, 2.154, 1.101),
                chevalet,
                k,
            )
        for k in range(2):
            n = (i + 1) + k
            installer(
                d,
                "Mur" + str(n),
                (x + 5.357 * i, y, z + (k - 0.5) * 3.613),
                -pi / 2 if i < 0 else pi / 2,
                (3.071, 3.17, 0.958),
                portique,
                n,
            )
        pot(d, x + 14.474, z + i * 3.017, y=y, choix=2 if i > 0 else 1)
        pot(d, x - 14.499 * i, z + i * 6.811, y=y, choix=1)
    for i in (-1, 0, 1):
        installer(d, "Outils", (x + 14.846, y, z + i * 1.874), pi / 2, (1.69, 2.014, 0.859), outillage)
    carpette(m, x, y + 0.015, z, 7.77, 5.644, "3e746b", "edad59")
    m.couronne(x, PLAFOND - 1.071, z, 0.082, 2.213, NOYER, BOIS, 15)
    hauteur = y + 3.711
    d.mouvement("Suspension", (x, hauteur, z), 0, (21, 0.0, 0.133, "y"), couronne)
    suspension(d, x, z, hauteur - 0.416, hauteur, taille=0.751, niveau=3.111, rayon=7.117)
    for i in (-1, 1):
        suspension(d, x + 12.375 * i, z, hauteur - 0.124, PLAFOND, taille=0.653, niveau=2.688, rayon=7.673)
    b.repere("Pinceaux", 0, 2.676)
    b.repere("Pigments", -4.52, -5.793)
    b.repere("Sculpture", 12.442, 0.104)
    b.repere("Bois", -12.216, 1.832)
    b.repere("Enseignes", 2.92, -1.621)
    for v in (
        ("hall", (7.561, 5.894), (0, 1.813, 0), 68),
        ("couronne", (0.126, 3.814), (0.091, 3.063, 0.244), 65),
        ("pinceaux", (-0.049, -1.637), (-0.662, 1.296, -0.443), 56),
        ("pigments", (-4.689, -4.871), (-4.446, 1.367, -7.271), 52),
        ("palette", (-2.482, 1.104), (-1.132, 0.993, 0.264), 51),
        ("revers", (-0.277, -5.672), (1.051, 1.84, 0.49), 61),
        ("chevalet", (-8.668, -0.534), (-8.297, 1.161, -2.253), 61),
        ("panneaux", (-2.861, 1.634), (-5.327, 1.872, 1.91), 59),
        ("poutres", (-11.207, 1.481), (-0.526, 3.595, -1.475), 63),
        ("vitrine", (-11.897, -1.282), (-8.214, 1.657, -10.959), 66),
        ("sculpture", (12.351, 0.185), (14.923, 1.132, -0.297), 61),
        ("bois", (-12.031, 0.862), (-15.448, 1.621, 2.311), 58),
    ):
        b.vue(*v)
    return d
