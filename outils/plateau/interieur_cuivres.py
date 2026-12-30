"""L’atelier du dinandier. Grand disque repoussé, batterie de cuisine et salon des lanternes."""

from math import sin, cos, tau, pi
from maillage import BOIS, LAITON, CUIVRE, FER
from maisons_metiers import Metier
from charpente_logis import place
from mobilier_interieur import NOYER, BRONZE, OR, pietement, carpette, bouquet, tenture, marqueterie
from ceramiques import tablette
from hotellerie import comptoir, installer, tabouret, fauteuil
from plantes_logis import pot
from objets_logis import caissette
from profils import tour, cercle
from orfevrerie_logis import verre
from outils_atelier import tas, marteau, pinces
from dinanderie import (
    gong,
    support_gong,
    bouilloire,
    bassine,
    poele,
    tulipe,
    etoile,
    ROUX,
    ROSE,
    BLEU,
    NUIT,
    ETAIN,
)


def dresser(d, x, z, mode):
    niveaux = (0.233, 1.062, 1.911)
    installer(d, "Dressoir", (x, 0, z), pi, (3.387, 2.139, 0.972), tablette, 3.376, 2.176, niveaux, 0.934)
    for i in range(3):
        for j, y in enumerate(niveaux):
            k = (i + j + mode) % 3
            a = pi - 0.389 + 0.147 * i
            u = x + (i - 1) * 1.047
            if (j + mode) % 2:
                d.serie("Bassine" + str(k), (u, y, z), a, bassine, k)
            else:
                d.serie("Bouilloire" + str(k), (u + 0.098, y, z), a, bouilloire, k)


def devant(d, b):
    m = d.lot("Comptoir", "Vente")
    z = -6.637
    d.repere("Disque martelé", 0, -4.12)
    d.repere("Poêles", -5.359, -4.499)
    d.repere("Cuivres étamés", 5.822, -3.578)
    carpette(m, 0, 0.014, z, 5.144, 2.919, NUIT, "d8a659")
    installer(d, "Montants", (0, 0.023, z), 0, (3.821, 3.476, 1.074), support_gong)
    d.serie("Gong", (0, 1.681, z), 0, gong)
    for k in (-1, 1):
        with m.repere(k * 2.983, 0, z):
            b.socle(2.983 * k, z, 0.712, 1.221, BLEU)
            with m.repere(y=0.714):
                bassine(m, int(k + 1))
        b.lanterne(k * 1.988, -4.907, ton="ffdda3", force=2.613)
    for j in range(2):
        dresser(d, 3.867 + j * 3.556, -1.16, j)
    with place(d, m, -6.787, -4.823, 0, 4.914, 1.231, 2.932, -pi / 2):
        comptoir(m, 4.91, teinte=BLEU, haut=0.911)
        for k in (-1, 1):
            m.taille_douce((k * 2.327, 1.946, -0.343), (0.126, 2.037, 0.137), NOYER, BOIS)
            m.boule((k * 2.327, 2.954, -0.341), (0.111, 0.139, 0.109), OR, LAITON, 10, 5)
            m.taille_douce((k * 2.323, 1.097, -0.337), (0.242, 0.356, 0.254), BRONZE, LAITON)
        m.fut((-2.577, 2.764, -0.267), (2.577, 2.764, -0.267), 0.039, 0.039, BRONZE, LAITON, 11)
        for i in range(5):
            r = 0.34 + 0.031 * cos(i * 4.8)
            with m.repere((i - 2) * 0.859, 2.252 - r, -0.267 + r * 0.282):
                poele(m, r, i % 3)
        for i in range(4):
            with m.repere((i - 1.5) * 1.164, 0.916, 0.166, 0.339):
                bassine(m, i % 3)
    with place(d, m, 6.964, -5.944, 0, 3.736, 1.546, 1.833, pi / 2):
        pietement(m, 3.734, 1.532, 0.846)
        for i in range(3):
            with m.repere(1.196 * (i - 1), 0.858, 0, 0.434 - 0.218 * i):
                bouilloire(m, i)
    for x, z in ((-7.994, -1.282), (7.978, -9.897), (-8.447, -9.337)):
        pot(d, x, z, choix=int(x < 0))
    with m.repere(7.071, 2.221, b.f + 0.349):
        marqueterie(m, 2.29, 1.351, "a4b8cb", "efc26e", "ab7959", "655344")
    for x, z in ((-5.597, -3.083), (-5.726, -7.007), (5.319, -3.119), (5.629, -7.539), (-6.363, -9.783)):
        b.lanterne(x, z, ton="fff0c1", force=2.123)
    d.vue("gong", (-0.308, 1.67, -2.323), (0.041, 1.826, -6.598), 52)
    d.vue("rayons", (1.517, 1.67, -5.137), (-0.273, 1.752, -6.332), 55)
    d.vue("maillet", (2.211, 1.67, -5.53), (1.528, 1.527, -6.261), 51)
    d.vue("poeles", (-4.171, 1.67, -4.114), (-6.613, 1.834, -4.693), 58)
    d.vue("reflecteur", (-5.36, 1.67, -5.544), (-6.604, 1.016, -4.406), 48)
    d.vue("bouilloires", (5.481, 1.67, -5.368), (6.817, 1.161, -6.138), 53)
    d.vue("etain", (5.221, 1.67, -3.36), (4.262, 1.291, -1.041), 57)


def etabli(d, b):
    m = d.lot("Etabli", "Atelier")
    h = b.h
    d.repere("Emboutissage", -3.49, -4.36, h)
    d.repere("Billot", 2.63, -4.232, h)
    d.repere("Gabarits", 6.927, -8.638, h)
    with place(d, m, -4.174, -6.226, h, 4.751, 1.49, 1.871):
        pietement(m, 4.751, 1.489, 0.856)
        with m.repere(y=0.864):
            for i in range(3):
                with m.repere(-1.631 + i * 0.235, 0, -0.478):
                    m.couronne(0, 0.307, 0, 0.082, 0.611, ROUX if i % 2 else ROSE, CUIVRE, 19)
                    m.couronne(0, 0.613, 0, 0.064, 0.007, "763e2e", CUIVRE, 19)
            m.taille_douce((-1.625, 0.061, 0.16), (1.146, 0.114, 0.674), NOYER, BOIS)
            with m.repere(-1.469, 0.122, 0.151, 0.277):
                marteau(m)
            m.couronne(0.071, 0.369, 0.047, 0.083, 0.74, BRONZE, LAITON, 18)
            m.boule((0.071, 0.687, 0.047), (0.343, 0.164, 0.343), ETAIN, FER, 22, 10)
            tour(
                m,
                (0.071, 0.891, 0.047),
                [(-0.029, 0.007), (-0.077, 0.281), (-0.187, 0.353), (-0.314, 0.446), (-0.332, 0.482)],
                ROSE,
                CUIVRE,
                37,
                nuance=0.151,
            )
            with m.repere(1.217, 0.007, -0.381):
                pinces(m)
            with m.repere(1.669, 0.003, 0.187):
                bassine(m, 1)
    installer(d, "Tabouret", (-5.481, h, -4.91), 0.148, (0.471, 0.818, 0.489), tabouret)
    installer(d, "Enclume", (3.239, h, -5.851), 0.316, (1.273, 1.067, 0.893), tas)
    # Les flans plats, le billot et le tas à emboutir se lisent depuis les deux établis.
    with place(d, m, 1.229, -6.291, h, 1.611, 1.358, 1.081):
        pietement(m, 1.61, 1.341, 0.736)
        for i in range(7):
            m.couronne(
                -0.203 + 0.043 * cos(i * 2.913),
                0.759 + 0.032 * i,
                -0.069 + 0.038 * sin(i * 1.634),
                0.477 - 0.021 * i,
                0.031,
                ROSE if i % 2 else ROUX,
                CUIVRE,
                30,
            )
        with m.repere(0.512, 0.753, -0.214, pi * 0.5):
            marteau(m)
    with m.repere(3.12, h + 1.031, -5.871, 0.653):
        m.couronne(0, 0.01, 0, 0.172, 0.028, ROUX, CUIVRE, 26)
    with m.repere(-8.957, h + 1.721, -7.469, -pi / 2):
        tenture(m, 1.037, 1.839, BLEU, bord=ROSE)

    with place(d, m, 7.898, -6.471, h, 4.016, 1.296, 1.853, pi / 2):
        pietement(m, 4.028, 1.283, 0.737)
        for i in range(3):
            u = (i - 1) * 1.237
            with m.repere(u, 0.749, 0.0):
                for j in range(3):
                    r = 0.497 - j * 0.051 - i * 0.029
                    v = j * 0.144
                    tour(
                        m,
                        (0, v, 0),
                        [
                            (0, r * 0.638),
                            (0.053, r * 0.694),
                            (0.163, r * 0.893),
                            (0.316, r),
                            (0.34, r - 0.034),
                            (0.106, r * 0.638),
                            (0.091, 0.039),
                        ],
                        (ROUX, ROSE, "a35947")[j],
                        CUIVRE,
                        26,
                        boucher=True,
                    )
    for i in range(2):
        installer(d, "Boite", (4.647, h + i * 0.613, -9.44), -0.188 * i, (1.242, 0.613, 0.761), caissette)
    for k in (-1, 1):
        with m.repere(k * 1.921, h + 1.537, b.f + 0.351):
            tenture(m, 1.057, 1.846, NUIT, bord=ROSE)
    pot(d, -8.613, -4.971, y=h, choix=3)
    pot(d, 7.969, -1.419, y=h, choix=0)
    for x, z in (
        (-5.874, -4.647),
        (-1.738, -6.611),
        (2.623, -3.287),
        (3.041, -6.873),
        (6.057, -7.419),
        (5.316, -2.017),
    ):
        b.lanterne(x, z, 1, ton="ffe8c7", force=2.387)
    d.vue("etabli", (-2.127, h + 1.67, -3.687), (-4.445, h + 1.264, -6.111), 59)
    d.vue("marteau", (-4.282, h + 1.67, -4.841), (-5.303, h + 1.049, -6.274), 47)
    d.vue("repousse", (-3.741, h + 1.67, -4.887), (-4.291, h + 1.489, -6.047), 52)
    d.vue("atelier", (5.213, h + 1.67, -4.014), (2.053, h + 1.137, -6.451), 59)
    d.vue("gabarits", (6.144, h + 1.67, -7.642), (7.996, h + 1.127, -5.813), 56)


def ciel(d, b):
    m = d.lot("Ciel", "Vente")
    h = b.e
    d.repere("Mobile solaire", 0, -3.641, h)
    d.repere("Lanternes serties", 5.81, -4.432, h)
    d.repere("Lampes de chevet", -5.152, -4.049, h)
    d.repere("Couleurs", -4.452, -8.267, h)
    z = -6.271
    with m.repere(0, h, z):
        tour(
            m,
            (0, 0, 0),
            [
                (0, 1.306),
                (0.121, 1.351),
                (0.161, 1.174),
                (0.493, 0.971),
                (0.521, 1.314),
                (0.696, 1.394),
                (0.724, 1.31),
            ],
            NUIT,
            BOIS,
            36,
            boucher=True,
        )
        for y, r in ((0.124, 1.342), (0.592, 1.364), (0.697, 1.392), (0.754, 1.164), (0.754, 0.886)):
            cercle(m, (0, y, 0), r, 0.022, ROSE, CUIVRE, 39, frontal=False)
        for j in range(16):
            with m.repere(a=tau * j / 16):
                m.poutre((0, 0.737, 0.527), (0, 0.737, 1.295), 0.023, ROSE, CUIVRE)
                m.couronne(0, 0.747, 0.912, 0.054, 0.021, OR, LAITON, 9)
        m.couronne(0, (b.t + 0.92) * 0.5, 0, 0.043, b.t - 1.026, BRONZE, LAITON, 14)
        with m.repere(y=1.729):
            verre(m, "d38a35", h=1.409)
        for v in (0.783, 2.911):
            m.couronne(0, v, 0, 0.162, 0.151, BRONZE, LAITON, 13)
    d.mouvement("Mobile", (0, h + 2.17, z), 0, (-113, 0.0, 0.161, "y"), etoile)
    d.pilier(0, z, 1.399, 2.36, h, n=21)
    d.lumiere((0, h + 1.708, z), "ffc078", 6.713, 2.964, 0.994)
    for i in range(4):
        x, z = 4.178 + i * 1.325, -6.544 + 0.419 * cos(i * 2.159)
        y = h + 1.685 + 0.177 * sin(1.733 * i)
        d.serie("Tulipe" + str(i), (x, y, z), i * 0.627, tulipe, i)
        m.fut((x, y + 0.512, z), (x, h + b.t - 0.137, z), 0.019, 0.019, BRONZE, LAITON, 9)
        m.couronne(x, h + 0.079, z, 0.478, 0.139, NOYER, BOIS, 26)
        m.couronne(x, h + 0.147, z, 0.469, 0.036, ROSE, CUIVRE, 26)
        with m.repere(x, h + 0.147, z):
            tour(
                m,
                (0, 0, 0),
                [(0, 0.429), (0.061, 0.387), (0.183, 0.216), (0.353, 0.233), (0.419, 0.411), (0.51, 0.428)],
                NUIT,
                BOIS,
                24,
                boucher=True,
            )
            for v, r in ((0.189, 0.216), (0.404, 0.393), (0.516, 0.421)):
                cercle(m, (0, v, 0), r, 0.022, ROSE, CUIVRE, 25, frontal=False)
            m.couronne(0, 0.529, 0, 0.336, 0.031, ETAIN, FER, 26)
        d.pilier(x, z, 0.453, 2.397, h)
        d.lumiere((x, y, z), ("ffbe76", "8ae0cd", "ff99bc", "ffdf98")[i], 3.987, 1.534, 0.691)
    with place(d, m, -5.796, -5.891, h, 4.464, 1.236, 2.033):
        comptoir(m, 4.461, teinte=NUIT, haut=0.936)
        for j in range(5):
            x = (j - 2) * 0.879
            v = 1.336 + 0.159 * sin(j * 4.169)
            tour(
                m,
                (x, 0.942, 0),
                [(0, 0.246), (0.044, 0.211), (0.11, 0.057), (v - 0.94, 0.062), (v - 0.912, 0.176)],
                ROSE,
                CUIVRE,
                17,
                boucher=True,
            )
            with m.repere(x, v + 0.391, 0):
                verre(m, "ffce89" if j % 2 else "b6ded8", h=0.57)
            d.lumiere((-5.796 + x, h + v + 0.377, -5.89), "fff1bd" if j % 2 else "9edadb", 3.819, 1.257, 0.824)
    carpette(m, -5.837, h + 0.013, -8.932, 5.562, 2.458, NUIT, "bb8946")
    for k in (-1, 1):
        installer(d, "Repos", (-5.864 + k * 1.494, h, -9.285), 0.878 * k, (0.998, 1.222, 0.914), fauteuil, BLEU)
    with place(d, m, -5.92, -9.166, h, 1.152, 0.749, 1.07):
        pietement(m, 1.143, 0.751, 0.512)
        bouquet(m, 0, 0.517, 0, 0.547, teinte=ROSE)
    for x, z in ((-5.027, -3.449), (4.97, -3.658), (-6.322, -9.439), (5.817, -9.066)):
        b.lanterne(x, z, 2, ton="ffdda6", force=1.419)
    pot(d, 8.094, -9.32, y=h, choix=1)
    pot(d, 7.416, -1.318, y=h, choix=3)
    d.vue("mobile", (0.468, h + 1.67, -3.367), (0, h + 1.597, -6.451), 58)
    d.vue("etoiles", (1.459, h + 1.67, -4.849), (0.538, h + 1.716, -5.231), 47)
    d.vue("verrerie", (2.721, h + 1.67, -3.962), (6.319, h + 1.318, -6.644), 57)
    d.vue("petales", (6.823, h + 1.67, -5.011), (6.935, h + 1.459, -6.481), 47)
    d.vue("veilleuses", (-2.836, h + 1.67, -3.916), (-6.941, h + 1.419, -5.837), 55)
    d.vue("repos", (-3.79, h + 1.67, -7.221), (-6.096, h + 0.991, -9.321), 57)


def construire(cle):
    def baie(b, j, i, n, typ):
        if not b and j == 2 and i in (0, 1, 2):
            return None
        if not b and j == 1 and i == 1:
            return None
        if b == 1 and j == 2 and i in (1, 2):
            return None
        if not b and j == 0:
            return "vue"
        return typ

    b = Metier(
        cle,
        (4.491, -3.286, -9.732, 1.767),
        haut=(-6.615, 0.266, -1.636, 1.734),
        tons=("dfc9aa", "e5cab1", "ad9d92"),
        carrelage=("776259", "906f59", "835f52", "92715c"),
        couleur=BLEU,
        hublot=baie,
        socle=0.927,
    )
    d = b.d
    d.plan["accueil"] = 1.936
    devant(d, b)
    etabli(d, b)
    ciel(d, b)
    return d
