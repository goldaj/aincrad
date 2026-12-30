"""Les trois portes de Tolbana. Chaque ensemble est construit dans l'axe du passage au sol."""

from math import sin, cos, pi
from maillage import BOIS, GRÈS, BLOC, LAITON, ÉMAIL, ÉTOFFE, LIMBE, FRUIT, melange
from mobilier_interieur import NOYER, CHENE, BRONZE, OR, vase
from charpente_logis import lanterne
from objets_logis import futaille, sac
from fournil import pain_rond, tresse
from profils import cercle
from rouages import roue
from plantes_logis import feuillage
from interieur_boulanger import gerbe
from jardins_moulins import jarres, sechoir, recul
from tour_meuniere import CENDRE, POUTRE, AVOINE

BLEU = "266371"
OLIVE = "617536"
ROSE = "ac5353"
MARRON = "7b3b22"
LINGE = "ede3bf"


def rameau(m, *, fruit=True):
    """Petit rameau pour l'enseigne et la table de tri de l'huilerie."""

    def t(i):
        return (-0.144 + 0.349 * i / 11 + 0.032 * sin(i * 0.497), -0.213 + 0.449 * i / 11, 0.056)

    for i in range(11):
        u, v = t(i), t(i + 1)
        m.fut(u, v, 0.009, 0.006, NOYER, BOIS, 5)
        for k in (-1, 1):
            x, y, z = u
            g = (x + k * (0.08 + 0.012 * sin(i * 1.117)), y + 0.127 + 0.011 * k, z + 0.017)
            m.face(
                [
                    u,
                    ((x + g[0]) * 0.5 + 0.027 * k, y + 0.063, z + 0.019),
                    g,
                    ((x + g[0]) * 0.5 - 0.028 * k, y + 0.058, z + 0.032),
                ],
                melange(OLIVE, 1.239 + 0.57 * cos(i * 2.293 + k)),
                LIMBE,
            )
        if i % 2 == 1 and fruit:
            m.boule(
                (u[0] + 0.019, u[1] + 0.017, 0.098),
                (0.03, 0.047, 0.03),
                "392c42" if i % 4 == 1 else "99a334",
                FRUIT,
                8,
                5,
            )


def pliage(m, ton=LINGE):
    """Grue stylisée en papier plié, signe d'atelier."""
    bec = (0.309, 0.145, 0)
    nuque = (0.179, 0.219, 0)
    base = (0.023, -0.067, 0)
    haut = (0.041, 0.028, 0)
    queue = (-0.283, 0.103, 0.015)
    for k in (-1, 1):
        joue = (0.194, 0.164, 0.027 * k)
        corps = (-0.029, -0.037, 0.067 * k)
        aile = (-0.171, 0.233, 0.198 * k)
        m.face([corps, queue, base], melange(ton, 0.891), ÉTOFFE)
        m.face([corps, haut, queue], ton, ÉTOFFE)
        m.face([corps, aile, haut], melange(ton, 1.039), ÉTOFFE)
        m.face([corps, (-0.112, 0.077, 0.139 * k), aile], melange(ton, 0.712), ÉTOFFE)
        m.face([corps, base, joue, haut], ton, ÉTOFFE)
        m.face([haut, joue, nuque], melange(ton, 0.844), ÉTOFFE)
        m.face([joue, nuque, bec], ton, ÉTOFFE)


def emblème(m, k):
    c = (BLEU, MARRON, "46556b")[k]
    m.disque(0, 0, -0.013, 0.456, NOYER, BOIS, 28, 0.102)
    for v in (-1, 1):
        with m.repere(0, 0, 0.042 if v > 0 else -0.074, pi if v < 0 else 0):
            m.disque(0, 0, 0, 0.411, c, ÉMAIL, 31, 0.033)
            cercle(m, (0, 0, 0.02), 0.416, 0.021, OR, LAITON, 32)
            if k == 0:
                with m.repere(0, 0, 0.06):
                    roue(m, 0.239, 16, OR)
                for i in range(12):
                    t = i * pi / 6
                    m.poutre(
                        (0.323 * sin(t), 0.323 * cos(t), 0.034),
                        (0.38 * sin(t), 0.38 * cos(t), 0.034),
                        0.024,
                        AVOINE,
                        LAITON,
                    )
            elif k == 1:
                rameau(m)
            else:
                with m.repere(0.041, -0.074, 0.159, -0.94):
                    pliage(m)
                m.disque(0.103, 0.211, 0.039, 0.081, "db7352", ÉMAIL, 21, 0.029)
                for i in (0, 1, 2):
                    m.bloc(
                        (0.02 - 0.017 * i, -0.199 - i * 0.044, 0.03),
                        (0.39 - 0.053 * i, 0.015, 0.013),
                        OR,
                        LAITON,
                    )


def console(m, k, x, y, z):
    m.bloc((x, y - 0.157, z), (0.124, 0.985, 0.163), POUTRE, BOIS)
    m.poutre((x, y + 0.161, z), (x, y + 0.161, z + 1.393), 0.088, BRONZE, LAITON)
    m.courbe(
        [(x, y - 0.466, z), (x, y - 0.343, z + 0.265), (x, y + 0.113, z + 0.564), (x, y + 0.211, z + 0.727)],
        [0.056, 0.039, 0.03, 0.021],
        NOYER,
        BOIS,
        8,
    )
    m.boule((x, y + 0.161, z + 1.394), (0.081, 0.081, 0.081), OR, LAITON, 9, 5)
    for t in (0.63, 1.107):
        m.couronne(x, y - 0.038, z + t, 0.017, 0.408, OR, LAITON, 8)
    with m.repere(x, y - 0.578, z + 0.869, -pi * 0.5):
        emblème(m, k)


def dais(m, ton, z, haut, l, profondeur):
    for k in (-1, 1):
        u = k * (l * 0.5 - 0.106)
        m.taille_douce((u, haut - 0.417, z - 0.025), (0.138, 0.937, 0.311), NOYER, BOIS, coupe=0.041)
        m.poutre((u, haut - 0.762, z), (u, haut - 0.284, z + profondeur * 0.81), 0.106, CHENE)
        m.poutre((u, haut - 0.05, z), (u, haut - 0.357, z + profondeur), 0.127, NOYER)
        m.boule((u, haut - 0.768, z + 0.141), (0.069, 0.069, 0.069), OR, LAITON, 9, 5)
    m.bloc((0, haut - 0.274, z + profondeur), (l, 0.102, 0.107), CHENE, BOIS)
    n = 13
    for i in range(n):
        c = ton if i % 2 == 0 else LINGE
        u = l * ((i + 0.5) / n - 0.5)
        w = l / n

        def p(t, k):
            return (u + k * w * 0.5, haut - 0.24 * t - 0.057 * sin(pi * t), z + profondeur * t)

        for j in range(5):
            m.face([p(j / 5, -1), p((j + 1) / 5, -1), p((j + 1) / 5, 1), p(j / 5, 1)], c, ÉTOFFE)
        h = haut - 0.24
        v = z + profondeur + 0.011
        m.bloc((u, h - 0.093, v), (w - 0.004, 0.192, 0.044), c, ÉTOFFE)
        for j in range(6):

            def q(a):
                return u + 0.481 * w * cos(pi * a / 6), h - 0.164 - 0.109 * sin(pi * a / 6), v + 0.026

            m.face([q(j), q(j + 1), (u, h - 0.173, v + 0.026)], c, ÉTOFFE)
            m.fut(q(j), q(j + 1), 0.01, 0.01, OR, LAITON, 5)


def coursive_exterieure(m, k):
    from galerie_moulin import ceinture
    from tour_meuniere import ancrage

    _, _, _, ton, _, s, _, _, x, z, a = ancrage(k)
    # La rue épouse le terrain à la porte. L'huilerie repose 25,8 cm plus bas dans le talus.
    origine = recul(k) if k else 0.0
    with m.repere(x, origine, z, a):
        cap = pi * 0.25 if not k else pi * 0.5
        ceinture(m, s, ton, cap)
        with m.repere(0, 8.35 * s, 0, -cap):
            m.bloc((0, 1.121 * s, 5.401 * s), (1.321 * s, 2.246 * s, 0.183 * s), POUTRE, BOIS)
            for i in range(-4, 5):
                m.taille_douce(
                    (i * 0.143 * s, 1.123 * s, 5.51 * s),
                    (0.137 * s, 2.256 * s, 0.047),
                    melange(ton, 1 + 0.145 * cos(i * 2.347)),
                    BOIS,
                    coupe=0.012,
                )
            for v in (-1, 1):
                m.taille_douce(
                    (v * 0.716 * s, 1.13 * s, 5.361 * s), (0.17, 2.314 * s, 0.476 * s), NOYER, BOIS, coupe=0.026
                )
                for y in (0.238, 1.722):
                    m.bloc((v * 0.39 * s, y * s, 5.539 * s), (0.452 * s, 0.081, 0.055), BRONZE, LAITON)
                    for i in range(3):
                        m.disque(v * (0.279 + 0.119 * i) * s, y * s, 5.579 * s, 0.019, OR, LAITON, 9, 0.023)
            m.bloc((0, 2.294 * s, 5.302 * s), (1.776 * s, 0.157, 0.638 * s), NOYER, BOIS)
            m.disque(0.351 * s, 1.084 * s, 5.594 * s, 0.072, OR, LAITON, 13, 0.131)
            m.bloc((0, 0.038, 5.461 * s), (1.547 * s, 0.126, 0.458 * s), CHENE, BOIS)


def pignon(m):
    # Le retour gauche du fournil n'apparaît pas sur le plan de la fontaine.
    # Frise en brique, linteaux et volets sur la seule rue latérale.
    m.bloc((-0.419, 0.082, 0.043), (5.212, 0.159, 0.217), CENDRE, GRÈS)
    for k in (-1, 1):
        m.bloc((-0.434 + 2.457 * k, 2.941, 0.061), (0.156, 5.364, 0.177), MARRON, BLOC)
        for i in range(14):
            m.bloc(
                (-0.434 + (2.47 - 0.097 * (i % 2)) * k, 0.397 + 0.372 * i, 0.075),
                (0.351, 0.159, 0.184),
                CENDRE,
                GRÈS,
            )
    for v in (5.316, 5.58):
        m.bloc((-0.434, v, 0.064), (5.381, 0.104, 0.267), NOYER, BOIS)
    for i in range(14):
        m.bloc((-2.882 + 0.379 * i, 5.439, 0.068), (0.159, 0.211, 0.242), MARRON, BLOC)
    for k in (-1, 1):
        x = -1.705 + 0.614 * k
        for i in range(4):
            m.bloc(
                (x + (i - 1.5) * 0.117, 4.089, 0.165),
                (0.114, 1.349, 0.075),
                melange(BLEU, 0.938 + 0.058 * i),
                BOIS,
            )
        for y in (3.551, 4.564):
            m.bloc((x, y, 0.208), (0.489, 0.089, 0.056), NOYER, BOIS)
            for u in (-1, 1):
                m.disque(x + u * 0.181, y, 0.237, 0.018, OR, LAITON, 7, 0.012)
    with m.repere(0.483, 4.414, 0.117):
        m.disque(0, 0, 0, 0.689, NOYER, BOIS, 36, 0.091)
        m.disque(0, 0, 0.066, 0.632, "724329", ÉMAIL, 39, 0.047)
        cercle(m, (0, 0, 0.103), 0.611, 0.022, OR, LAITON, 39)
        for k in (-1, 1):
            m.courbe(
                [(k * (0.05 + 0.391 * sin(j * 0.134)), 0.387 - 0.792 * cos(j * 0.093), 0.104) for j in range(9)],
                0.012,
                AVOINE,
                BOIS,
                5,
            )
            for i in range(8):
                x = 0.174 + 0.266 * sin(i * 0.216)
                y = -0.323 + 0.059 * i
                m.poutre((k * x, y, 0.1), (k * (x + 0.088), y - 0.01, 0.109), 0.041, AVOINE, BOIS)
                m.poutre((k * x, y, 0.1), (k * (x - 0.027), y + 0.096, 0.109), 0.04, OR, LAITON)
        for j in range(6):
            with m.repere(0.113 * sin(j * 2.583), 0.192 + 0.133 * cos(j * 2.583), 0.113):
                m.disque(0, 0, 0, 0.099, LINGE, ÉMAIL, 12, 0.036)
        m.disque(0, 0.166, 0.146, 0.119, OR, LAITON, 14, 0.054)


def carillon(m, a):
    pignon(m)
    coursive_exterieure(m, 0)
    # La rue va vers la gauche du front vitré, les trois vitrines regardent la place.
    console(m, 0, 1.193, 3.456, -0.09)
    dais(m, BLEU, 0, 3.514, 2.127, 1.004)
    for k in (-1, 1):
        m.taille_douce((k * 0.763, 1.276, 0.03), (0.167, 2.537, 0.186), NOYER, BOIS, coupe=0.038)
        for t in (0.16, 1.994, 2.22):
            m.bloc((k * 0.763, t, 0.053), (0.192, 0.084, 0.184), BRONZE, LAITON)
        for t in (0.329, 1.828):
            m.bloc((k * 0.329, t, 0.056), (0.621, 0.065, 0.053), BRONZE, LAITON)
            for i in range(3):
                m.disque(k * (0.161 + i * 0.181), t, 0.084, 0.016, OR, LAITON, 7, 0.011)
    with m.repere(-1.217, 2.778, 0.328):
        lanterne(m, 0.457, 0.176, teinte="ffca74")
        m.bloc((0, 0.441, -0.201), (0.093, 0.089, 0.59), NOYER, BOIS)
    m.bloc((0, 0.046, 0.216), (1.72, 0.143, 0.774), CENDRE, GRÈS)
    a.bloc((0, 0.044, 0.216), (1.72, 0.143, 0.774), CENDRE)
    for k in (-1, 1):
        with m.repere(1.597 * k, 0.013, 0.424, 0.331 * k):
            with m.repere(-0.094, 0, 0.046):
                sac(m, 0.691, 0.299, "be9052", ouvert=True)
            with m.repere(-0.083, 0.615, 0.061):
                gerbe(m)
        a.bloc((1.571 * k, 0.538, 0.416), (0.602, 1.066, 0.695), CENDRE)
    vitrine(m)
    with a.repere(2.193, 0, -4.267, -pi * 0.5):
        for j in (-1, 0, 1):
            a.bloc((2.519 * j, 0.647, 0.328), (2.108, 0.88, 0.707), CENDRE)


def vitrine(m):
    # La découpe de ces trois cadres est exactement celle de bati_tilleul.boulange.
    with m.repere(2.193, 0, -4.267, -pi * 0.5):
        for j in (-1, 0, 1):
            with m.repere(2.519 * j, 0, 0):
                for k in (-1, 1):
                    m.taille_douce((0.959 * k, 1.083, 0.123), (0.113, 1.531, 0.142), NOYER, BOIS, coupe=0.019)
                    m.bloc((0.961 * k, 1.826, 0.139), (0.191, 0.096, 0.159), BRONZE, LAITON)
                m.taille_douce((0, 0.88, 0.357), (2.107, 0.11, 0.658), CHENE, BOIS, coupe=0.026)
                for v in (-0.731, 0.731):
                    m.poutre((v, 0.329, 0.064), (v, 0.866, 0.492), 0.147, NOYER)
                    m.bloc((v, 0.438, 0.116), (0.132, 0.657, 0.176), NOYER, BOIS)
                m.bloc((0, 0.942, 0.365), (2.031, 0.02, 0.537), LINGE, ÉTOFFE)
                for k in (-1, 1):
                    m.bloc((0, 0.958, 0.365 + 0.213 * k), (2.034, 0.014, 0.026), BLEU, ÉTOFFE)
                    if j == 0:
                        with m.repere(0.479 * k, 0.963, 0.371, k * 0.128):
                            tresse(m, 0.737)
                    else:
                        for i in range(2):
                            with m.repere(k * (0.23 + 0.498 * i), 0.954, 0.388, 0.573 * k + i * 0.369):
                                if i and j == 1:
                                    feuillage(m, h=0.197, r=0.143, vif=True)
                                else:
                                    pain_rond(m, 0.187 - i * 0.014, i + j, ("bb5e29", "e18b37")[i])
                for r in range(16):

                    def q(i):
                        return 0.963 * cos(i * pi / 16), 1.825 + 0.81 * sin(i * pi / 16), 0.153

                    m.poutre(q(r), q(r + 1), 0.114, NOYER)
                m.bloc((0, 1.825, 0.161), (1.922, 0.069, 0.094), BLEU, BOIS)


def paillasse(m, x, y, z, ton):
    """Petit établi de tri, lames séparées et assemblages traversants."""
    for k in (-1, 1):
        for v in (-1, 1):
            m.taille_douce(
                (x + k * 0.524, y + 0.38, z + v * 0.241), (0.093, 0.76, 0.093), NOYER, BOIS, coupe=0.017
            )
            m.bloc((x + k * 0.524, y + 0.087, z + v * 0.241), (0.103, 0.087, 0.103), BRONZE, LAITON)
        m.bloc((x, y + 0.679, z + k * 0.269), (1.198, 0.132, 0.086), ton, BOIS)
        m.bloc((x + 0.524 * k, y + 0.205, z), (0.11, 0.092, 0.591), POUTRE, BOIS)
    m.bloc((x, y + 0.219, z), (1.223, 0.066, 0.094), NOYER, BOIS)
    for i in range(-1, 2):
        m.taille_douce((x, y + 0.788, z + i * 0.218), (1.274, 0.082, 0.211), CHENE, BOIS, coupe=0.018)


def huilerie(m, a):
    coursive_exterieure(m, 1)
    jarres(m, a, rameau)
    # La route à l'est est plus haute que le pied de la tour. Trois degrés rattrapent le chemin.
    console(m, 1, -1.318, 3.456, -0.497)
    dais(m, "8c3527", -0.523, 3.797, 2.911, 1.552)
    for i in range(3):
        niveau = 0.267 - 0.063 * i
        largeur = 4.834 - i * 0.153
        p = 1.859 if not i else 1.038 if i == 1 else 1.213
        z = (0.351, 1.797, 2.921)[i]
        m.bloc((0, niveau - 0.673, z), (largeur, 1.203, p), MARRON, BLOC)
        a.bloc((0, niveau - 0.702, z), (largeur, 1.404, p), CENDRE)
        for t in range(9):
            m.taille_douce(
                (largeur * (t - 4) / 9, niveau - 0.074, z),
                (largeur / 9 - 0.004, 0.145, p - 0.013),
                melange(CENDRE, 0.897 + 0.107 * cos(0.9 * t + i)),
                GRÈS,
                coupe=0.018,
            )
        m.bloc((-largeur * 0.5 - 0.006, niveau - 0.222, z), (0.103, 0.109, p), NOYER, BOIS)
        for t in range(3):
            m.bloc((-largeur * 0.5, niveau - 0.532 - t * 0.246, z), (0.117, 0.147, p - 0.019), CENDRE, GRÈS)
    for z in (0.131, 1.174, 2.24, 3.377):
        x = -2.248 + z * 0.047
        m.bloc((x, 0.628, z), (0.14, 1.171, 0.151), NOYER, BOIS)
        m.bloc((x, 1.168, z), (0.181, 0.133, 0.188), BRONZE, LAITON)
        m.boule((x, 1.271, z), (0.094, 0.094, 0.094), OR, LAITON, 10, 5)
    for y in (0.491, 1.061):
        m.poutre((-2.249, y, 0), (-2.082, y, 3.411), 0.104, CHENE)
    a.bloc((-2.152, 0.686, 1.735), (0.238, 1.034, 3.403), CENDRE)
    for i in range(9):
        x = -2.221 + 0.015 * i
        z = 0.31 + i * 0.358
        m.bloc((x, 0.783, z), (0.056, 0.548, 0.056), POUTRE, BOIS)
        m.disque(x, 0.767, z + 0.036, 0.055, OR, LAITON, 10, 0.058)
    with m.repere(-1.572, 0.268, 0.598, -0.171):
        futaille(m, 0.816, 0.373)
        with m.repere(0.119, 0.818, -0.046):
            vase(m, 0, 0, 0, 0.457, OLIVE, anse=True)
            with m.repere(0.007, 0.52, 0, 0.88):
                rameau(m)
            with m.repere(-0.101, 0.53, 0.06, -1.92):
                rameau(m)
        vase(m, -0.019, 0.817, 0.191, 0.262, ROSE)
        vase(m, -0.19, 0.817, 0.055, 0.21, LINGE)
    a.bloc((-1.543, 0.962, 0.602), (0.794, 1.376, 0.834), CENDRE)
    with m.repere(1.562, 0.263, 0.583, -0.32):
        with m.repere(-0.088, 0, 0.073):
            futaille(m, 0.95, 0.316)
        with m.repere(0.419, 0, -0.214):
            futaille(m, 0.771, 0.246)
        with m.repere(-0.076, 0.956, 0.071):
            feuillage(m, h=0.573, r=0.338, vif=True)
        for x in (-0.121, 0.091):
            vase(m, x, 0, 0.63 + 1.08 * x, 0.418 + x, "736430", anse=True)
    a.bloc((1.614, 0.86, 0.801), (0.95, 1.203, 1.265), CENDRE)


def papeterie(m, a):
    coursive_exterieure(m, 2)
    sechoir(m, a)
    console(m, 2, -1.403, 3.816, -0.371)
    dais(m, "426862", -0.484, 4.088, 3.094, 1.716)
    # Papiers suspendus et gabarits de pliage.
    for i in range(-6, 7):
        m.taille_douce(
            (i * 0.34, 0.081, 0.77),
            (0.334, 0.166, 2.38),
            melange(CHENE, 0.893 + 0.107 * cos(3.21 * i)),
            BOIS,
            coupe=0.018,
        )
        for z in (0.128, 1.834):
            m.couronne(i * 0.34, 0.164, z, 0.024, 0.014, BRONZE, LAITON, 7)
    a.bloc((0, 0.043, 0.762), (4.396, 0.228, 2.38), CENDRE)
    m.bloc((0, 0.042, 2.134), (3.403, 0.093, 0.37), CENDRE, GRÈS)
    a.bloc((0, 0.042, 2.134), (3.403, 0.093, 0.37), CENDRE)
    with m.repere(1.672, 0.169, 0.869, pi * 0.5):
        paillasse(m, 0, 0, 0, BLEU)
        for i in range(21):
            with m.repere(-0.304, 0.836 + 0.006 * i, 0.005, 0.12 * sin(0.931 * i)):
                m.bloc((0, 0, 0), (0.383, 0.006, 0.502), LINGE if i % 2 else AVOINE, ÉTOFFE)
        for x, z, h, c in ((-0.297, 0, 1.045, ROSE), (0.307, 0.013, 0.926, LINGE)):
            with m.repere(x, h, z, 0.674 * x):
                pliage(m, c)
    a.bloc((1.681, 0.723, 0.873), (0.73, 1.25, 1.297), CENDRE)
    with m.repere(-1.639, 0.169, 0.641):
        feuillage(m, h=0.851, r=0.341)
        with m.repere(-0.066, 0, 0.543):
            feuillage(m, h=0.419, r=0.21, vif=True)
    a.bloc((-1.681, 0.844, 0.88), (0.723, 1.441, 1.196), CENDRE)
    for k in (-1, 1):
        for i in range(3):
            x = k * (1.316 - i * 0.342)
            z = 1.194
            y = 2.613 + i * 0.274
            m.fut((x, 3.887, z), (x, y, z), 0.009, 0.009, BRONZE, LAITON, 5)
            with m.repere(x, y - 0.07, z, i * 0.395 + k * 1.162):
                pliage(m, (ROSE, AVOINE, LINGE)[i])
