"""Des poudres à la préparation des épices. L’herbier et les bouquets se lisent à deux hauteurs."""

from math import sin, cos, tau, pi, sqrt
from maillage import BOIS, LAITON, ÉTOFFE, FRUIT, PATE, LIMBE
from maisons_metiers import Metier
from charpente_logis import place
from mobilier_interieur import CHENE, NOYER, BRONZE, OR, pietement, bouquet, vase, parchemin, marqueterie
from brocante import balance, pile
from ceramiques import tablette, coupe
from soieries import laize
from hotellerie import comptoir, installer, tabouret
from plantes_logis import pot
from objets_logis import panier, sac, futaille
from fruiterie import feuille
from aromates import mesure, tiroirs, piments, herbes, moulin, pilon, flacon, VERDE, ROUGE, COLORIS


def armoire(d, x, z, *, y=0.0, a=0.0, mode=0):
    niveaux = (0.219, 0.824, 1.451, 2.1)
    installer(d, "Flacons", (x, y, z), a, (2.869, 2.611, 0.719), tablette, 2.846, 2.636, niveaux, 0.719)
    for i in range(7):
        for j, h in enumerate(niveaux):
            k = (i + j * 2 + mode) % 6
            u = (i - 3) * 0.361
            p = (x + u * cos(a) - 0.167 * sin(a), y + h, z + u * sin(a) + 0.167 * cos(a))
            d.serie("Fiole" + str(k), p, a + 0.284 * cos(i * 3.431), flacon, k)


def pavillon(m):
    """Toile bicolore reprise sur deux pentes avec des queues découpées sur le devant."""
    for k in (-1, 1):
        m.taille_douce((4.071 * k, 1.786, -0.061), (0.174, 3.54, 0.169), NOYER, BOIS)
        for v in (0.23, 1.213, 2.696, 3.356):
            m.taille_douce((4.07 * k, v, -0.058), (0.241, 0.12, 0.246), OR, LAITON)
        m.poutre((4.071 * k, 2.818, 0.016), (3.339 * k, 3.351, 0.013), 0.067, CHENE, BOIS)
        m.poutre((4.071 * k, 3.492, -0.27), (0, 4.259, -0.27), 0.106, NOYER, BOIS)
        m.poutre((4.07 * k, 3.494, -0.996), (4.07 * k, 3.259, 1.03), 0.105, NOYER, BOIS)
        m.poutre((4.075 * k, 3.024, 0), (4.077 * k, 3.273, 0.981), 0.058, BRONZE, LAITON)
    m.fut((-4.198, 3.329, -0.039), (4.192, 3.329, -0.039), 0.049, 0.049, BRONZE, LAITON, 13)
    for i in range(12):
        c = ROUGE if i % 2 else "e5b164"

        def pt(u, v):
            x = (i - 6 + u) * 0.696
            y = 4.26 - 0.822 * abs(x) / 4.176 - 0.408 * v - 0.09 * sin(v * pi) - 0.051 * cos(u * pi * 2)
            return x, y, -1.088 + 2.331 * v

        laize(m, pt, c, 9, 7)
        x, y, z = pt(0.5, 1.0)
        for k in (-1, 1):
            u, v, _ = pt(0.5 + 0.5 * k, 1.0)
            m.face([(x, y, z), (u, v, z), (u, v - 0.341, z + 0.018), (x, y - 0.587, z + 0.041)], c, ÉTOFFE)
            m.poutre((u, v - 0.316, z + 0.046), (x, y - 0.537, z + 0.073), 0.027, OR, LAITON)
        m.disque(x, y - 0.249, z + 0.036, 0.071, OR, LAITON, 4, 0.034)
        m.boule((x, y - 0.606, z + 0.049), (0.054, 0.096, 0.054), BRONZE, LAITON, 10, 5)


def boutique(d, b):
    m = d.lot("Comptoir", "Vente")
    d.repere("Balance et poudres", 0, -2.671)
    d.repere("Épices en grains", -5.853, -3.685)
    d.repere("Séchoir", 6.277, -3.843)
    z = -4.828
    with place(d, m, 0, z, 0, 8.398, 1.411, 1.862):
        pavillon(m)
        comptoir(m, 7.919, caissons=9, haut=0.846, teinte=VERDE)
        with m.repere(y=0.861):
            m.taille_douce((0, 0.086, 0), (1.209, 0.162, 0.784), NOYER, BOIS)
            with m.repere(y=0.167):
                balance(m)
        for k in (-1, 1):
            d.bloc((k * 4.072, 2.134, z), (0.211, 2.687, 0.201), plan=False)
        for j in range(8):
            x = (j - 3.5) * 0.81 + (0.619 if j >= 4 else -0.619)
            d.serie("Epice" + str(j), (x, 0.858, z + 0.088), 0.071 * sin(j), mesure, j)
            d.serie("Gousses" + str(j % 3), (x, 3.329, z - 0.016), 0.077 * j, piments, j % 3)
    for k in (-1, 1):
        b.lanterne(k * 2.186, -2.651, ton="ffcb85", force=2.261)
        b.bras(4.086 * k, -4.766, 2.208, ton="ffcf89")
    with place(d, m, -7.988, -3.48, 0.0, 1.994, 3.633, 0.189):
        m.taille_douce((0, 0.098, 0), (2.0, 0.186, 3.632), NOYER, BOIS, coupe=0.063)
        for k in (-1, 1):
            for i in range(4):
                x = -7.988 + k * 0.474
                z = -3.48 + (i - 1.5) * 0.883
                installer(
                    d,
                    "Sac" + str(i),
                    (x, 0.189, z),
                    0.369 * i,
                    (0.826, 0.946, 0.836),
                    sac,
                    0.88 + 0.181 * sin(i),
                    0.407,
                    ("bc8154", "dad4a7", "cfab79", "aa764f")[i],
                    i % 3 != 0,
                )
    with place(d, m, 8.302, -4.211, 0.0, 3.995, 1.162, 2.906, pi / 2):
        pietement(m, 3.996, 1.156, 0.778)
        for k in (-1, 1):
            m.taille_douce((k * 1.873, 1.804, -0.307), (0.143, 2.117, 0.151), NOYER, BOIS)
        m.fut((-2.103, 2.708, -0.306), (2.103, 2.708, -0.306), 0.031, 0.031, OR, LAITON, 10)
        for i in range(5):
            n = (i + 1) % 4
            d.serie("Herbe" + str(n), (8.608, 2.709, -4.211 + (i - 2) * 0.721), pi * 0.5, herbes, n)
            d.serie("Epice" + str(i), (8.211, 0.789, -4.211 + (i - 2) * 0.747), pi * 0.5, mesure, i)
    installer(d, "Meuble", (-6.813, 0, -0.965), pi, (2.668, 2.516, 0.853), tiroirs)
    armoire(d, -3.816, -0.981, a=pi)
    armoire(d, 4.331, -0.948, a=pi, mode=3)
    pot(d, 8.871, -1.124, choix=3)
    pot(d, -9.491, -7.474, choix=1)
    for i, x in enumerate((5.167, 6.486, 7.714)):
        installer(d, "Fut", (x, 0, -7.653), 0.13 * i, (0.964, 0.921, 0.971), futaille, 0.931, 0.478)
        with m.repere(x, 0.934, -7.653, a=-0.433):
            if i == 0:
                panier(m)
            elif i == 1:
                coupe(m, 0.441, VERDE)
            else:
                bouquet(m, 0, 0, 0, 0.68)
    for x, z in ((-6.49, -3.136), (-7.431, -5.796), (5.618, -2.431), (6.994, -5.235)):
        b.lanterne(x, z, ton="ffe2af", force=2.426)
    d.vue("banne", (0.116, 1.67, -1.376), (0, 1.979, -4.637), 68)
    d.vue("safran", (-1.899, 1.67, -3.413), (-2.537, 1.144, -4.698), 52)
    d.vue("gousses", (2.846, 1.67, -3.004), (2.003, 2.456, -4.724), 57)
    d.vue("sacs", (-5.539, 1.67, -3.177), (-7.703, 0.956, -3.917), 59)
    d.vue("marchand", (-6.022, 1.67, -3.643), (-5.341, 1.419, -0.883), 64)
    d.vue("tiroirs", (-6.193, 1.67, -2.729), (-6.831, 1.336, -1.473), 51)
    d.vue("sechoir", (6.079, 1.67, -3.602), (8.546, 1.689, -4.507), 58)
    d.vue("liens", (7.098, 1.67, -3.617), (8.539, 2.153, -4.128), 52)


def herbier(m):
    """Quatre planches d’étude sur pupitre. Échantillon, tige et annotation géométrique."""
    for k in (-1, 1):
        m.taille_douce((k * 1.989, 0.158, 0), (0.171, 0.316, 1.108), NOYER, BOIS)
        m.taille_douce((k * 1.989, 1.24, 0), (0.123, 2.369, 0.154), CHENE, BOIS)
        m.boule((k * 1.989, 2.464, 0), (0.091, 0.126, 0.091), OR, LAITON, 10, 7)
    for v in (0.641, 2.106):
        m.taille_douce((0, v, 0), (4.159, 0.163, 0.182), NOYER, BOIS)
    for i in range(4):
        with m.repere((i - 1.5) * 0.939, 1.379, 0.052):
            m.taille_douce((0, 0, 0), (0.913, 1.309, 0.099), VERDE if i % 2 else ROUGE, BOIS, k=2)
            m.taille_douce((0, 0, 0.053), (0.822, 1.224, 0.037), "dbbf89", PATE, k=2)
            for k in (-1, 1):
                m.poutre((k * 0.369, -0.563, 0.073), (k * 0.369, 0.569, 0.073), 0.017, OR, LAITON)
            for j in range(4):
                m.bloc(
                    (0.024 * sin(i * j), -0.503 + 0.026 * j, 0.083),
                    (0.531 - 0.143 * sin(j * 3.921 + i), 0.007, 0.006),
                    "865332",
                    BOIS,
                )
            m.courbe(
                [(-0.163, -0.332, 0.079), (-0.082, -0.071, 0.102), (0.041, 0.107, 0.099), (0.099, 0.417, 0.093)],
                0.012,
                "48602c",
                BOIS,
                6,
            )
            for j in range(6):
                a = j % 2 * 2 - 1
                x = -0.117 + j * 0.037
                y = -0.204 + j * 0.094
                m.courbe(
                    [
                        (x, y, 0.094),
                        (x + 0.129 * a, y + 0.113, 0.101),
                        (x + 0.203 * a, y + 0.161 + 0.048 * cos(i + j), 0.098),
                    ],
                    [0.014, 0.042, 0.005],
                    ("54702c", "387060", "a07031", "63762d")[i],
                    LIMBE,
                    7,
                )
            for j in range(7):
                a = tau * j / 7
                m.boule(
                    (0.105 + 0.074 * sin(a), 0.404 + 0.071 * cos(a), 0.101),
                    (0.063, 0.057, 0.024),
                    ("bc5331", "8d4563", "7a5073", "ca921f")[i],
                    FRUIT,
                    8,
                    4,
                )
            m.disque(0.101, 0.401, 0.126, 0.047, OR, LAITON, 9, 0.014)


def atelier(d, b):
    h = b.h
    m = d.lot("Herboriste", "Atelier")
    d.repere("Moulin à épices", -3.822, -3.176, h)
    d.repere("Mortier et pilon", 1.887, -3.082, h)
    d.repere("Planches d’herbier", 7.189, -3.271, h)
    with place(d, m, -4.657, -4.788, h, 3.892, 1.461, 2.903):
        pietement(m, 3.894, 1.451, 0.608)
        with m.repere(y=0.616):
            moulin(m)
            with m.repere(-1.346, 0, 0.0):
                pilon(m)
            with m.repere(1.364, 0, 0.0):
                sac(m, 0.789, 0.327, "dcaa7a", True)
    with place(d, m, 1.677, -4.344, h, 4.522, 1.376, 1.961):
        pietement(m, 4.522, 1.376, 0.859)
        with m.repere(y=0.864):
            pilon(m)
            for i in range(3):
                with m.repere((i - 1) * 0.434 + 1.339, 0.0, -0.353):
                    flacon(m, i + 2)
            with m.repere(-1.31, 0, 0.048, 0.207):
                parchemin(m, 0, 0, 0, 0.874, 0.661, enluminure=True)
            with m.repere(1.483, 0, 0.291):
                coupe(m, 0.314, ROUGE)
                for i in range(31):
                    a = i * 2.39
                    v = 0.216 * sqrt((i + 0.5) / 31.0)
                    m.boule(
                        (v * sin(a), 0.118 + 0.024 * sin(i), v * cos(a)),
                        (0.034, 0.026, 0.037),
                        COLORIS[(i % 2) + 3],
                        FRUIT,
                        8,
                        4,
                    )
            with m.repere(-1.991, 0, 0.198):
                pile(m, 5, 3)
    installer(d, "Tabouret", (0.246, h, -5.511), 0.277, (0.471, 0.89, 0.484), tabouret)
    installer(d, "Herbier", (8.796, h, -4.459), pi / 2, (4.162, 2.617, 1.116), herbier)
    armoire(d, -8.536, -1.092, y=h, a=pi, mode=4)
    installer(d, "Casiers", (-8.793, h, -5.73), -pi / 2, (2.668, 2.529, 0.843), tiroirs)
    with place(d, m, 6.538, -7.451, h, 3.863, 1.136, 1.654):
        pietement(m, 3.864, 1.136, 0.776, CHENE)
        for i in range(7):
            vase(
                m,
                (i - 3) * 0.51,
                0.789,
                0.151 * cos(i),
                0.573 + 0.104 * sin(i),
                ("3e737a", "d6a467", "77342a")[i % 3],
                anse=i % 2 == 0,
            )
    with m.repere(6.489, h + 2.059, b.f + 0.349):
        marqueterie(m, 2.818, 1.296, "bd9cba", "f4af64", "ae5336", "624652")
    with place(d, m, -3.511, -1.181, h, 4.584, 1.279, 1.389, pi):
        pietement(m, 4.573, 1.279, 0.793)
        for j in range(4):
            with m.repere((j - 1.5) * 1.114, 0.807, -0.03):
                coupe(m, 0.379, VERDE)
                for i in range(11):
                    a = 2.411 * i
                    feuille(
                        m,
                        (0, 0.127, 0),
                        a,
                        0.314,
                        0.181 * sin(a * 1.713) ** 2 + 0.138,
                        "5b8434" if i % 2 else "6b7925",
                    )
        m.fut((-2.234, 2.741, 0), (2.234, 2.741, 0), 0.036, 0.036, BRONZE, LAITON, 10)
        for k in (-1, 1):
            m.couronne(k * 2.076, 2.019, 0, 0.069, 2.442, NOYER, BOIS, 11)
        for i in range(5):
            d.serie(
                "Herbe" + str(i % 4), (-3.511 + (i - 2) * 0.807, h + 2.742, -1.189), 0.239 * i, herbes, i % 4
            )
    pot(d, 9.054, -1.266, y=h, choix=0)
    pot(d, 2.919, -1.319, y=h, choix=3)
    for x, z in (
        (-6.984, -3.337),
        (-3.116, -3.767),
        (0.916, -2.323),
        (2.237, -5.86),
        (6.691, -4.296),
        (6.376, -6.736),
    ):
        b.lanterne(x, z, 1, ton="ffdda9", force=2.676, taille=0.42)
    d.vue("moulin", (-2.731, h + 1.67, -2.537), (-4.886, h + 1.413, -4.861), 54)
    d.vue("manivelle", (-4.632, h + 1.67, -3.272), (-4.599, h + 1.946, -4.748), 57)
    d.vue("mortier", (1.008, h + 1.67, -2.539), (1.942, h + 1.215, -4.218), 58)
    d.vue("planche", (6.823, h + 1.67, -4.016), (8.873, h + 1.392, -4.208), 49)
    d.vue("revers", (4.621, h + 1.67, -2.943), (8.765, h + 1.291, -4.43), 57)
    d.vue("botanique", (-3.893, h + 1.67, -3.225), (-3.511, h + 1.451, -1.274), 62)
    d.vue("vases", (5.046, h + 1.67, -5.561), (6.322, h + 1.414, -7.488), 63)


def construire(cle):
    def baie(b, j, i, n, typ):
        if not b and j == 2 and i in (1, 2, 3):
            return None
        if b and j == 2 and i == 0:
            return None
        if b and j == 0 and i == 0:
            return None
        if not j and not b:
            return "vue"
        return typ

    b = Metier(
        cle,
        (-6.982, 2.581, -7.362, 1.797),
        tons=("e6bd83", "dfc598"),
        couleur=ROUGE,
        hublot=baie,
        socle=0.823,
        carrelage=("a56e46", "9d6546", "b6754b", "99604b"),
    )
    d = b.d
    d.plan["accueil"] = 1.24
    boutique(d, b)
    atelier(d, b)
    return d
