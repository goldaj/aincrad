"""Maison des soieries. Du dais de présentation à la chaîne du métier de l’étage."""

from math import sin, cos, tau, pi, sqrt
from maillage import BOIS, LAITON, ÉTOFFE
from maisons_metiers import Metier
from charpente_logis import place
from mobilier_interieur import CHENE, NOYER, OR, carpette, pietement, bouquet, tenture
from sellerie import fuseau, teinture, tabletier
from hotellerie import fauteuil, installer, tabouret
from plantes_logis import pot
from objets_logis import linge, glace
from profils import cercle
from interieur_occasion import veilleuse, rayonnage
from brocante import coffre_tapis
from soieries import SOIES, FIL, metier, laize, dais, cascade, rayon, cerceau, ciseaux

PRUNE = "793a5a"
LAGON = "206969"


def nappes(m, i):
    a = 1.374
    b = 0.359
    pente = 0.748
    l = a + b + 2 * pente

    def point(u, v):
        t = v * l - pente
        d = max(0.0, -t, t - a - b)
        w = 0.942 * (u - 0.5) + 0.011 * sin(7.0 * u + v * 1.723)
        return (
            w,
            0.052 - d + 0.017 * sin(17.23 * u + 1.23 * v),
            min(a + b, max(0.0, t)) - 0.5 * (a + b) + 0.083 * sin(u * 4 * pi + v) * d,
        )

    laize(m, point, SOIES[i], 27, 11)
    for k in (-1, 1):
        for j in range(13):
            x, y, z = point((j + 0.5) / 13, 1 if k == 1 else 0)
            m.fut((x, y, z), (x + 0.012 * cos(j), y - 0.086, z + 0.026 * k), 0.01, 0.018, FIL, ÉTOFFE, 6)


def estrade(d, b):
    m = d.lot("Comptoir", "Commerce")
    x, z = 0.0, -4.631
    d.repere("Soies et galons", 0.014, -3.067)
    carpette(m, x, 0.014, z, 5.951, 3.349, PRUNE, "ce9554")
    with place(d, m, x, z, 0.024, 4.538, 1.714, 1.172):
        pietement(m, 4.534, 1.677, 0.853, NOYER)
        for i, k in enumerate((5, 9, 4, 0)):
            with m.repere((i - 1.5) * 1.045, 0.851, 0):
                nappes(m, k)
                if i == 0:
                    bouquet(
                        m, -0.18, 0.071, -0.299, 0.511, teinte="d5925c", petales=("ffeaba", "fe9f82", "e86063")
                    )
                if i == 2:
                    with m.repere(0.031, 0.054, 0.021, -0.51):
                        cerceau(m, "3c5a73")
                if i == 1:
                    for j in range(6):
                        with m.repere((j % 3 - 1) * 0.201, 0.06, 0.212 * (j // 3)):
                            fuseau(m, SOIES[(j + 1) % 10], 0.079, 0.246)
                if i == 3:
                    with m.repere(y=0.071):
                        linge(m, n=3)
    # Quatre panneaux soyeux lisibles entre les perles du ciel de lit.
    with m.repere(0, 0, -6.483):
        m.taille_douce((0, 0.086, 0.013), (4.931, 0.162, 0.721), NOYER, BOIS)
        for k in (-1, 1):
            m.taille_douce((2.389 * k, 1.602, -0.042), (0.112, 3.188, 0.138), NOYER, BOIS)
            m.boule((k * 2.39, 3.241, -0.044), (0.107, 0.141, 0.107), OR, LAITON, 10, 5)
            for y in (0.296, 2.411, 2.934):
                m.taille_douce((k * 2.39, y, -0.041), (0.155, 0.071, 0.176), OR, LAITON)
        m.fut((-2.417, 2.84, -0.057), (2.42, 2.84, -0.057), 0.027, 0.027, CHENE, BOIS, 10)
        for i, j in enumerate((8, 2, 3, 7)):
            d.serie("Rideau" + str(j), ((i - 1.5) * 1.162, 0.101, -6.483), 0, cascade, j)
    d.bloc((0, 1.501, -6.49), (4.947, 3.011, 0.736))
    # Les laizes s'ouvrent en éventail autour de la suspension centrale.
    cy = b.h - 0.608
    with m.repere(x, cy, z):
        cercle(m, (0, 0, 0), 0.518, 0.033, OR, LAITON, 42, frontal=False)
        for i in range(10):
            a = tau * (i + 0.5) / 10
            dist = (1 / sqrt((sin(a) / 3.466) ** 2 + (cos(a) / 1.766) ** 2)) - 0.51
            with m.repere(-sin(a) * 0.514, 0, cos(a) * 0.514, a):
                dais(m, (PRUNE, "e4ad55", LAGON, "df7b62", "8e2c47")[i % 5], dist)
            if not i % 2:
                m.poutre((-0.518 * sin(a), 0, 0.518 * cos(a)), (0, 0.388, 0), 0.022, OR, LAITON)
    b.lanterne(x, z, ton="ffcf97", taille=0.62, force=2.41)
    for k in (-1, 1):
        b.bras(k * 2.393, -6.403, 2.221, ton="ffe2b7", force=1.721)
    d.vue("dais", (-0.242, 1.67, -1.207), (0, 1.961, -4.943), 72)
    d.vue("coupons", (-2.083, 1.67, -2.841), (0.474, 0.96, -4.592), 52)
    d.vue("noeud", (3.274, 1.67, -4.586), (1.424, 1.411, -6.447), 44)
    d.vue("plis", (-4.662, 1.67, -3.819), (0.961, 2.343, -4.723), 61)


def salon(d, b):
    m = d.lot("Etoffes", "Commerce")
    for j in range(2):
        installer(d, "Rouleaux" + str(j), (4.397 + 2.878 * j, 0, -1.104), pi, (2.776, 2.592, 1.173), rayon, j)
    d.repere("Rouleaux", 5.722, -2.984)
    with place(d, m, -8.591, -4.036, 0, 3.344, 0.671, 2.809, -pi / 2):
        m.taille_douce((0, 1.411, -0.229), (3.43, 2.817, 0.143), NOYER, BOIS)
        for i, k in enumerate((5, 4, 3)):
            with m.repere((i - 1) * 1.108, 0.039, 0.037):
                cascade(m, k)
    installer(d, "Tapis", (-6.883, 0, -1.397), 2.917, (1.651, 1.913, 0.921), coffre_tapis, 1)
    installer(d, "Tapis2", (-6.517, 0, -8.379), 0.154, (1.651, 1.913, 0.921), coffre_tapis, 2)
    pot(d, -3.795, -1.32, choix=1)
    pot(d, -7.915, -7.164, choix=3)
    carpette(m, 6.724, 0.013, -5.02, 3.41, 4.211, LAGON, "cfb173")
    for i, k in enumerate((-1, 1)):
        installer(
            d,
            "Essai" + str(i),
            (k * 6.811, 0, -5.839 if k > 0 else -6.237),
            k * 0.826,
            (0.97, 1.327, 0.954),
            fauteuil,
            PRUNE if k > 0 else LAGON,
            largeur=0.96,
        )
    with place(d, m, 8.627, -5.062, 0, 2.156, 0.672, 2.946, pi / 2):
        m.taille_douce((0, 0.269, 0), (2.128, 0.534, 0.672), NOYER, BOIS)
        m.taille_douce((0, 1.724, -0.094), (2.01, 2.392, 0.188), PRUNE, BOIS)
        with m.repere(0, 1.657, 0.029):
            glace(m, 1.749, 2.063)
            for a in range(4):
                with m.repere((a % 2 * 2 - 1) * 0.674, (a // 2 * 2 - 1) * 0.81, 0.046):
                    m.disque(0, 0, 0, 0.127, OR, LAITON, 4, 0.015)
                    m.disque(0, 0, 0.009, 0.088, PRUNE, ÉTOFFE, 4, 0.012)
                    m.disque(0, 0, 0.018, 0.044, OR, LAITON, 8, 0.014)
        for k in (-1, 1):
            m.disque(k * 0.591, 0.246, 0.341, 0.17, OR, LAITON, 4, 0.022)
            m.disque(k * 0.591, 0.246, 0.353, 0.128, PRUNE, ÉTOFFE, 4, 0.018)
        with m.repere(0, 0.224, 0.343):
            m.disque(0, 0, 0, 0.143, OR, LAITON, 12, 0.026)
        for k in (-1, 1):
            m.couronne(k * 1.011, 1.683, 0.043, 0.066, 2.39, CHENE, BOIS, 10)
            m.boule((k * 1.011, 2.924, 0.043), (0.088, 0.124, 0.088), OR, LAITON, 10, 6)
    for x, z in ((-6.64, -3.147), (5.642, -3.432), (6.843, -7.743), (-4.713, -6.085)):
        b.lanterne(x, z, ton="ffd6b5", force=2.327)
    d.vue("rouleaux", (4.243, 1.67, -3.615), (5.389, 1.397, -1.254), 63)
    d.vue("fauteuil", (3.464, 1.67, -3.696), (7.318, 1.471, -5.363), 65)
    d.vue("coffre", (-4.783, 1.67, -3.549), (-6.753, 1.056, -1.239), 55)


def atelier(d, b):
    h = b.h
    m = d.lot("Tissage", "Atelier")
    d.repere("Métier à tisser", -3.862, -1.318, h)
    d.repere("Cadres à broder", 3.362, -2.548, h)
    d.repere("Teintures", 6.859, -6.787, h)
    installer(d, "Metier", (-4.326, h, -4.254), 0, (3.014, 2.369, 2.737), metier)
    with place(d, m, -4.326, -2.492, h, 1.479, 0.428, 0.551):
        pietement(m, 1.487, 0.414, 0.52, CHENE)
        m.taille_douce((0, 0.537, 0), (1.386, 0.067, 0.417), PRUNE, ÉTOFFE, coupe=0.084)
    for k in (-1, 1):
        with m.repere(-4.616 + k * 0.584, h + 1.528, -8.948):
            tenture(m, 0.827, 1.632, LAGON if k < 0 else PRUNE)
    with place(d, m, -8.397, -4.417, h, 3.376, 0.962, 2.217, -pi / 2):
        pietement(m, 3.367, 0.96, 0.859)
        with m.repere(y=0.867):
            for i in range(3):
                y = 0.138 + 0.463 * i
                m.taille_douce((0, y, 0.147 - 0.239 * i), (3.299, 0.054, 0.328), CHENE, BOIS)
                for k in (-1, 1):
                    m.taille_douce((1.479 * k, y * 0.5, 0.148 - 0.239 * i), (0.097, y, 0.161), NOYER, BOIS)
                for j in range(12):
                    ton = SOIES[(i * 4 + j) % 12]
                    d.serie(
                        "Bobine" + ton,
                        (-8.25 - i * 0.239, h + 0.894 + y, -4.417 - (j - 5.5) * 0.251),
                        0,
                        fuseau,
                        ton,
                        0.1,
                        0.326,
                    )
    pot(d, -7.712, -1.286, y=h, choix=0)
    veilleuse(d, -7.858, -7.64, 1, h)
    with place(d, m, 3.933, -4.27, h, 3.841, 1.504, 1.319):
        pietement(m, 3.841, 1.504, 0.824, CHENE)
        with m.repere(0, 0.841, 0):
            m.taille_douce((0, 0, 0), (3.757, 0.032, 1.433), LAGON, ÉTOFFE)
            for i in range(2):
                with m.repere(-0.431 + 1.364 * i, 0.011, -0.096 + 0.211 * i, 0.274 - 0.488 * i):
                    cerceau(m, (PRUNE, "204873")[i])
            with m.repere(-1.252, 0.023, 0.34, -0.347):
                ciseaux(m)
            for i in range(5):
                with m.repere(-1.652 + 0.257 * i, 0.018, -0.437 + 0.167 * sin(i * 1.481)):
                    fuseau(m, SOIES[i + 1], 0.078, 0.276)
            with m.repere(1.377, 0.028, -0.419):
                linge(m, 0.54, 0.27, n=3)
    for i, k in enumerate((-1, 1)):
        installer(
            d, "Tabouret", (4.027 + i * 0.717, h, -4.269 + 0.997 * k), k * 0.54, (0.472, 0.815, 0.467), tabouret
        )
    with place(d, m, 6.627, -8.33, h, 3.731, 1.16, 2.212):
        pietement(m, 3.731, 1.163, 0.949, NOYER)
        with m.repere(y=0.954):
            tabletier(m)
            for j in range(8):
                with m.repere((j - 3.5) * 0.354, 0, 0.313):
                    teinture(m, SOIES[j])
    rayonnage(d, 3, 8.314, -4.143, y=h, a=pi / 2)
    pot(d, 7.372, -1.329, y=h, choix=3)
    for x, z in ((-3.393, -2.72), (-6.793, -5.921), (0.718, -3.714), (4.738, -4.251), (6.298, -7.516)):
        b.lanterne(x, z, 1, force=2.683, ton="ffdea9", taille=0.483)
    d.vue("metier", (-1.457, h + 1.67, -1.396), (-4.37, h + 1.231, -4.112), 58)
    d.vue("trame", (-4.244, h + 1.67, -1.687), (-4.314, h + 1.104, -4.179), 44)
    d.vue("chaine", (-6.402, h + 1.67, -6.551), (-4.787, h + 1.349, -4.31), 53)
    d.vue("bobines", (-6.719, h + 1.67, -3.153), (-8.276, h + 1.513, -4.662), 58)
    d.vue("broderie", (1.067, h + 1.67, -2.173), (4.32, h + 1.148, -4.597), 61)
    d.vue("petales", (3.156, h + 1.67, -3.126), (3.658, h + 0.877, -4.238), 50)
    d.vue("teintures", (5.687, h + 1.67, -6.539), (6.442, h + 1.414, -8.208), 49)
    d.vue("balcon", (3.407, h + 1.67, -1.894), (4.117, h + 1.041, 0.576), 63)


def construire(cle):
    def baie(b, j, i, n, typ):
        if b and j == 0 and i == 3:
            return "rideau"
        if j == 3 and i == 1 and not b:
            return None
        if j == 2 and (b and i == 0 or not b and i in (1, 2)):
            return None
        return typ

    b = Metier(
        cle, (4.412, -3.214, -8.046, 1.721), tons=("eed0b2", "eabc93"), couleur=PRUNE, hublot=baie, socle=0.919
    )
    d = b.d
    d.plan["accueil"] = 1.37
    estrade(d, b)
    salon(d, b)
    atelier(d, b)
    return d
