"""Boulangerie des rues, à la mesure de la devanture aux deux étals couverts."""

from math import sin, cos, pi
from maillage import BOIS, BLOC, LAITON, ÉTOFFE, PATE, ÉMAIL
from maisons_metiers import Metier
from charpente_logis import place
from mobilier_interieur import CHENE, NOYER, OR, BRONZE, pietement, carpette, bouquet, vase, tenture, marqueterie
from objets_logis import panier, sac, futaille, linge, caissette
from hotellerie import comptoir, installer, compagnie, fauteuil
from vaisselle import verseuse, tasse, corbeille
from interieur_occasion import rayonnage, veilleuse
from plantes_logis import pot
from fournil import foyer, claies, pain_rond, tresse, gateau, presentoir, CRAIE
from profils import tour, cercle

RUBIS = "923a2c"
MIEL = "da923e"


def gerbe(m):
    """Épis de blé séchés attachés sous une ferrure. Le nœud retient toutes les tiges."""
    m.taille_douce((0, 0.149, -0.138), (0.248, 0.341, 0.087), NOYER, BOIS, k=2, coupe=0.054)
    m.fut((0, 0.149, -0.13), (0, 0.149, 0.158), 0.036, 0.028, BRONZE, LAITON, 10)
    m.boule((0, 0.149, 0.156), (0.045, 0.044, 0.044), OR, LAITON, 8, 5)
    for i in range(-4, 5):
        h = 0.884 + 0.087 * cos(i * 4.83) - 0.027 * abs(i)
        tx, tz = i * 0.084, 0.045 * cos(i * 1.72)

        def p(v):
            return (tx * v + tx * 0.171 * v * v, 0.159 + h * v, tz * v + sin(i * 4.12) * 0.046)

        m.fut(p(-0.526), p(1.174), 0.009, 0.004, "c19a55", PATE, 6)
        for j in range(7):
            a = p(0.709 + 0.046 * j)
            for k in (-1, 1):
                m.fut(
                    a,
                    (a[0] + 0.043 * k + 0.011 * i, a[1] + 0.077, a[2] + 0.012 * k),
                    0.023,
                    0.008,
                    ("dfad43", "ecc15b", "e49824")[(i + j + k) % 3],
                    PATE,
                    6,
                )
        for k in (-1, 1):
            m.courbe(
                [p(0.19), (0.107 * k + 0.34 * tx, 0.541, tz), (0.196 * k + 0.641 * tx, 0.619, tz - 0.043)],
                [0.017, 0.026, 0.004],
                "a78738",
                PATE,
                5,
            )
    m.couronne(0, 0.154, 0, 0.101, 0.099, RUBIS, ÉTOFFE, 17)
    m.couronne(0, 0.154, 0, 0.102, 0.018, OR, LAITON, 17)
    for k in (-1, 1):
        m.courbe(
            [
                (0, 0.149, 0.102),
                (0.172 * k, 0.204, 0.128),
                (0.207 * k, 0.127, 0.122),
                (0.097 * k, 0.119, 0.078),
                (0.186 * k, -0.243, 0.021),
            ],
            [0.028, 0.034, 0.037, 0.027, 0.039],
            RUBIS,
            ÉTOFFE,
            7,
        )


def buches(m):
    for i in range(3):
        for j in range(4 - i):
            x = (j - (3 - i) * 0.5) * 0.212
            y = 0.126 + 0.193 * i
            m.fut((x, y, -0.436), (x, y, 0.428), 0.119, 0.106, "663f2c", BOIS, 10)
            m.fut((x, y, 0.428), (x, y, 0.439), 0.087, 0.089, "ce9862", BOIS, 10)
            cercle(m, (x, y, 0.441), 0.061, 0.005, "b78455", BOIS, 10, pans=4)


def pelle(m):
    m.taille_douce((0, 0.364, 0), (0.542, 0.727, 0.052), CHENE, BOIS, k=2, coupe=0.092)
    m.fut((0, 0.609, 0.016), (0, 2.411, -0.031), 0.041, 0.033, NOYER, BOIS, 10)
    m.bloc((0, 0.681, 0.019), (0.117, 0.139, 0.058), BRONZE, LAITON)
    cercle(m, (0, 2.446, -0.031), 0.057, 0.011, BRONZE, n=13)


def fariner(m):
    """Planche à pétrir, miche en cours, emporte-pièces et rouleau de buis."""
    m.taille_douce((0, 0.023, 0), (1.922, 0.047, 1.091), NOYER, BOIS, coupe=0.083)
    for i in range(63):
        x, z = m.r.uniform(-0.661, 0.472), m.r.uniform(-0.436, 0.421)
        m.couronne(x, 0.053, z, m.r.uniform(0.009, 0.051), 0.006, CRAIE, PATE, 7)
    for i in range(4):
        m.boule((-0.672, 0.131, -0.381 + 0.249 * i), (0.161, 0.107, 0.099), "e3c194", PATE, 12, 7)
    m.boule((-0.039, 0.084, -0.116), (0.392, 0.057, 0.243), "e5cda9", PATE, 23, 7)
    m.fut((-0.349, 0.135, 0.251), (0.41, 0.135, 0.251), 0.087, 0.087, "c58852", BOIS, 14)
    m.fut((-0.533, 0.135, 0.251), (0.61, 0.135, 0.251), 0.022, 0.025, CHENE, BOIS, 11)
    for i in range(3):
        with m.repere(0.704, 0.049, -0.292 + i * 0.289):
            tour(m, (0, 0, 0), [(0, 0.089), (0.101, 0.089), (0.097, 0.08), (0, 0.08)], BRONZE, LAITON, 8 + i)


def appret(m):
    pietement(m, 4.173, 1.48, 0.912, CHENE)
    with m.repere(y=0.923):
        fariner(m)
        for i in range(3):
            x = 1.383 + 0.119 * sin(i)
            z = (i - 1) * 0.412
            tour(
                m,
                (x, 0, z),
                [
                    (0, 0.072),
                    (0.021, 0.116),
                    (0.106, 0.182),
                    (0.171, 0.197),
                    (0.181, 0.187),
                    (0.074, 0.141),
                    (0.044, 0.018),
                ],
                "8f5842",
                ÉMAIL,
                17,
            )
            m.couronne(x, 0.121, z, 0.151, 0.037, ("ebcb8a", "f2dec1", "c8a265")[i], PATE, 17)
        with m.repere(-1.487, 0, 0, 0.112):
            panier(m, 0.33, 0.352, charge="pommes")


def boulange(d, b):
    m = d.lot("Four", "Atelier")
    d.repere("Sole et fournée", -5.943, -5.367)
    d.repere("Pains et brioches", 4.317, -3.616)
    # Le four occupe la joue située entre deux fenêtres. Le conduit aligne les trois niveaux.
    with place(d, m, -8.714, -5.142, 0, 3.546, 2.291, b.h - 0.246, -pi / 2):
        foyer(m, b.h - 0.247)
    d.plan["eclats"]["foyer"] = [-8.949, 1.268, -5.142]
    with place(d, m, -8.913, -2.681, 0, 0.577, 0.521, 2.462, -pi / 2):
        pelle(m)
    for j in range(2):
        installer(d, "Buches", (-9.146, 0, -7.625 - j), -pi / 2, (0.89, 0.616, 0.91), buches)
    d.lumiere((-7.936, 1.516, -5.164), "ff822a", 5.943, 4.396, 1.919)
    d.lumiere((-8.169, 1.933, -5.213), "ffab3d", 4.297, 1.967, 1.316)
    installer(d, "Caisse", (-6.686, 0, -1.092), pi, (1.81, 0.764, 0.86), caissette, 1.801, 0.76, 0.841)
    for i in range(2):
        installer(
            d,
            "Sac" + str(i),
            (-6.267 - i * 0.851, 0.763, -1.112),
            0.35 * i,
            (0.605, 0.891, 0.61),
            sac,
            0.873,
            0.281,
            "e1ba76" if i else "bc985d",
            True,
        )
    with place(d, m, 0, -6.244, 0, 5.171, 1.16, 1.432):
        comptoir(m, 5.171, teinte=RUBIS, haut=1.047)
        for i in range(4):
            d.serie(
                "Patisseries" + str(i % 3), ((i - 1.5) * 1.276, 1.052, -6.172), 0.077 * cos(i), presentoir, i % 3
            )
    # Portique et toile du comptoir suspendue aux deux montants.
    with m.repere(0, 0, -6.516):
        for k in (-1, 1):
            m.taille_douce((k * 2.444, 2.346, 0), (0.128, 2.614, 0.133), NOYER, BOIS)
            for y in (1.318, 2.661, 3.249):
                m.bloc((k * 2.444, y, 0), (0.176, 0.071, 0.186), BRONZE, LAITON)
            d.bloc((k * 2.444, 2.156, -6.516), (0.144, 2.297, 0.14), plan=False)
        m.bloc((0, 3.538, 0), (5.466, 0.191, 0.176), NOYER, BOIS)
        for i in range(9):
            x = (i - 4) * 0.577
            ton = RUBIS if i % 2 == 0 else CRAIE
            m.poutre((x, 3.497, 0), (x, 3.176, 0.844), 0.042, ton, ÉTOFFE, 0.578)
            m.bloc((x, 3.011, 0.841), (0.579, 0.341, 0.059), ton, ÉTOFFE)
            m.face([(x - 0.288, 2.843, 0.87), (x, 2.687, 0.891), (x + 0.288, 2.843, 0.87)], ton, ÉTOFFE)
            m.disque(x, 2.948, 0.882, 0.053, OR, LAITON, 4, 0.037)
    for j in range(2):
        installer(d, "Fournee" + str(j), (4.492 + 3.332 * j, 0, -1.156), pi, (2.86, 2.381, 0.866), claies, j)
    with place(d, m, 6.382, -6.154, 0, 4.341, 1.47, 1.271):
        pietement(m, 4.347, 1.459, 0.859, CHENE)
        with m.repere(y=0.868):
            m.bloc((0, 0.009, 0), (2.661, 0.017, 1.503), RUBIS, ÉTOFFE)
            for k in (-1, 1):
                m.bloc((0, -0.116, 0.743 * k), (2.66, 0.25, 0.033), RUBIS, ÉTOFFE)
                m.bloc((k * 1.221, 0.019, 0), (0.061, 0.009, 1.452), CRAIE, ÉTOFFE)
                with m.repere(k * 1.721, 0.0, -0.233):
                    panier(m, 0.29, 0.327, anse=False)
                with m.repere(k * 1.72, 0.0, 0.361):
                    pain_rond(m, 0.218, 0, "c58d42")
                for i in range(3):
                    with m.repere((i - 1) * 0.864, 0.023, 0.374 * k):
                        if k > 0:
                            tresse(m)
                        else:
                            gateau(m, 0.266, ("a2262c", "dfa353", "78558a")[i])
    b.lanterne(-5.189, -3.392, ton="ffcc8f")
    b.lanterne(1.748, -2.771, ton="ffe9c6", force=2.113)
    b.lanterne(6.513, -4.636, ton="ffce86")
    b.lanterne(6.447, -9.873, ton="ffdd98")
    for x in (-1.396, 1.396):
        b.lanterne(x, -5.607, ton="ffdb98", taille=0.319, force=1.743)
    pot(d, -3.227, -1.424, choix=0)
    pot(d, 8.739, -9.706, choix=3)
    # Les gerbes tressées posent un rappel de la façade devant les murs nus.
    for x, z, a in (
        (-9.642, -1.827, -pi / 2),
        (-9.646, -9.897, -pi / 2),
        (9.677, -5.653, pi / 2),
        (5.009, -10.97, 0),
    ):
        d.serie("Gerbe", (x, 1.976, z), a, gerbe)
    for y in (1.665, 2.127):
        with m.repere(-0.247, y, -8.833):
            m.taille_douce((0, 0, 0), (2.587, 0.081, 0.346), NOYER, BOIS)
            for j in (-1, 1):
                m.poutre((j * 0.98, 0, 0.096), (j * 0.98, -0.251, -0.161), 0.055, BRONZE, LAITON)
            for j in range(5):
                vase(
                    m,
                    (j - 2) * 0.478,
                    0.041,
                    0.013,
                    0.271 + 0.071 * sin(j + y * 11.0),
                    ("7e4043", "b37d34", "75855a", "935435", "3d675e")[(j + int(y)) % 5],
                    anse=j % 2 == 1,
                )
    with m.repere(0, 2.838, -5.533):
        m.disque(0, 0.126, 0, 0.267, BRONZE, LAITON, 24, 0.073)
        m.disque(0, 0.126, 0.024, 0.223, RUBIS, ÉMAIL, 24, 0.067)
        for k in (-1, 0, 1):
            m.fut((0, -0.041, 0.076), (0.117 * k, 0.281 - abs(k) * 0.06, 0.076), 0.009, 0.01, OR, LAITON, 6)
            for i in range(4):
                x = 0.024 * k * (i + 1.314)
                y = 0.132 + 0.054 * i - 0.049 * abs(k)
                for j in (-1, 1):
                    m.fut(
                        (x, y - 0.061, 0.076),
                        (x + 0.028 * j + 0.016 * k, y - 0.007, 0.076),
                        0.016,
                        0.005,
                        OR,
                        LAITON,
                        6,
                    )
    d.vue("epis", (7.186, 1.67, -4.349), (9.827, 2.201, -5.627), 52)
    d.vue("boutique", (-0.064, 1.67, -1.661), (0.117, 1.859, -6.469), 71)
    d.vue("tartes", (0.518, 1.67, -4.812), (0.121, 1.198, -6.305), 47)
    d.vue("sole", (-5.745, 1.67, -3.411), (-8.146, 1.41, -5.311), 58)
    d.vue("fournil", (-3.396, 1.67, -4.02), (-8.517, 1.832, -5.062), 59)
    d.vue("brioches", (4.318, 1.67, -3.586), (6.591, 1.363, -1.147), 52)
    d.vue("tresses", (7.185, 1.67, -4.761), (6.241, 0.941, -5.787), 53)
    d.vue("etal", (2.517, 1.67, -3.852), (7.191, 1.3, -4.486), 64)


def conduit(m, d, h, g):
    """Le maçonnage thermique se prolonge derrière le four, sans traverser une baie."""
    with place(d, m, -9.327, -5.142, h, 1.52, 1.086, g, pi * 0.5):
        for i in range(13):
            m.bloc(
                (0, (i + 0.5) * g / 13.0, 0),
                (1.428, g / 13.0 - 0.009, 0.993),
                ("94543d", "a8604a", "92503a")[i % 3],
                BLOC,
            )
        for v in (0.162, 0.711, g - 0.147):
            m.taille_douce((0, v, 0), (1.487, 0.133, 1.055), NOYER, BOIS)
        for v in (0.251, g - 0.237):
            m.taille_douce((0, v, 0), (1.49, 0.044, 1.057), BRONZE, LAITON)
        for i in range(3):
            m.disque((i - 1) * 0.387, 1.578, 0.503, 0.163, OR, LAITON, 4, 0.034)
            m.disque((i - 1) * 0.387, 1.578, 0.527, 0.114, RUBIS, ÉMAIL, 4, 0.042)


def petrin(d, b):
    m = d.lot("Petrin", "Atelier")
    h = b.h
    conduit(m, d, h, b.t - 0.276)
    d.repere("Pétrin", -0.867, -4.132, h)
    d.repere("Grenier à farine", 5.735, -6.64, h)
    installer(d, "Farine", (-1.847, h, -5.962), 0.044, (4.211, 1.376, 1.493), appret)
    with place(d, m, 6.488, -9.474, h, 4.379, 2.127, 1.422):
        m.taille_douce((0, 0.121, 0), (4.38, 0.226, 2.12), NOYER, BOIS, coupe=0.056)
        for i in range(8):
            x = (i % 4 - 1.5) * 0.973
            with m.repere(x, 0.239, 0.464 if i < 4 else -0.479, m.r.uniform(-0.476, 0.43)):
                if i % 3 == 0:
                    futaille(m, 0.985, 0.381, bois=CHENE)
                else:
                    sac(m, 0.851 + 0.211 * cos(i), 0.33, "ddd0ae" if i % 2 else "c59b67", i < 4)
    for i in range(2):
        installer(
            d,
            "Caisse",
            (6.997 + i * 0.188, h + i * 0.761, -4.606),
            0.078 * i,
            (1.81, 0.764, 0.86),
            caissette,
            1.801,
            0.76,
            0.841,
        )
    with place(d, m, -7.135, -1.384, h, 3.664, 1.27, 1.436, pi):
        pietement(m, 3.664, 1.27, 0.971, CHENE)
        with m.repere(y=0.98):
            with m.repere(-1.151, 0, 0):
                linge(m)
            with m.repere(-0.328, 0, 0):
                panier(m, 0.318, 0.347, charge="linge")
            for k in range(3):
                vase(
                    m,
                    0.383 + 0.53 * k,
                    0,
                    0.063,
                    0.361 + k * 0.111,
                    ("753f25", "eaba86", "36554a")[k],
                    anse=True,
                )
    for i in range(3):
        with place(d, m, -5.941 + i * 0.594, -7.942, h, 0.492, 0.351, 0.697):
            sac(m, 0.677, 0.231, CRAIE, i != 1)
    pot(d, 9.015, -3.924, y=h, choix=2)
    d.vue("petrin", (-5.347, h + 1.67, -4.441), (-0.551, h + 1.059, -6.076), 61)
    d.vue("pate", (-1.527, h + 1.67, -4.603), (-1.932, h + 0.919, -5.971), 49)
    d.vue("grain", (3.671, h + 1.67, -6.566), (7.13, h + 0.969, -9.371), 57)
    d.vue("linge", (-6.147, h + 1.67, -3.816), (-6.917, h + 1.248, -1.343), 56)


def the(d, b):
    m = d.lot("Salon", "Commerce")
    h = b.e
    d.repere("Salon de thé", -4.981, -5.313, h)
    d.repere("Table des gâteaux", 4.434, -5.539, h)
    conduit(m, d, h, b.t - 0.148)
    for j, x in enumerate((-5.928, 1.554, 7.357)):
        z = -6.924 if j == 0 else -7.623 if j == 1 else -4.297
        carpette(m, x, h + 0.013, z, 3.476, 4.229, RUBIS if j != 1 else "557668", "e2b875")
        installer(d, "The", (x, h, z), 0.126 * j, (1.734, 0.991, 0.865), compagnie)
        for k in (-1, 1):
            t = RUBIS if j == 0 else "435f69"
            installer(
                d,
                "Siege" + t,
                (x, h, z + k * 1.479),
                (pi if k == 1 else 0) + 0.136 * k,
                (0.89, 1.173, 0.86),
                fauteuil,
                t,
            )
    with place(d, m, 6.727, -9.736, h, 4.328, 1.07, 1.56):
        comptoir(m, 4.321, teinte="894128", caissons=4)
        with m.repere(y=1.132):
            for i in range(3):
                with m.repere((i - 1) * 1.111, 0, 0):
                    tour(
                        m,
                        (0, 0, 0),
                        [(0, 0.181), (0.042, 0.153), (0.097, 0.05), (0.241, 0.058), (0.279, 0.241)],
                        OR,
                        LAITON,
                        14,
                    )
                    with m.repere(y=0.282):
                        gateau(m, 0.267, ("963137", "734256", "e99339")[i])
            with m.repere(-1.741, 0, 0):
                verseuse(m)
            for i in range(3):
                tasse(m, 1.813, (i - 1) * 0.279, 0.16 * i, True)
    with m.repere(6.513, h + 1.897, -11.037):
        marqueterie(m, 2.179, 0.966, "6da7bb", "f1d7ac", "728d41", "335751", clocher=False)
    rayonnage(d, 2, -2.302, -10.511, y=h)
    rayonnage(d, 3, -8.963, -2.201, y=h, a=-pi / 2)
    with place(d, m, -4.717, -1.336, h, 2.812, 1.117, 1.517, pi):
        pietement(m, 2.815, 1.116, 0.818)
        with m.repere(y=0.828):
            bouquet(m, -0.774, 0, -0.013, 0.456)
            with m.repere(x=0.179):
                corbeille(m, m.r)
            with m.repere(x=0.892):
                corbeille(m, m.r)
    for x in (-7.074, -3.786):
        with m.repere(x, h + 1.807, -10.994):
            tenture(m, 0.856, 1.755, RUBIS, branches=6)
    veilleuse(d, -7.769, -6.263, 1, h)
    pot(d, -8.431, -9.916, y=h, choix=1)
    pot(d, 8.85, -1.186, y=h, choix=3)
    d.vue("salon", (-2.828, h + 1.67, -3.677), (-6.144, h + 1.361, -6.837), 61)
    d.vue("the", (-4.431, h + 1.67, -6.638), (-5.779, h + 0.721, -6.894), 63)
    d.vue("buffet", (3.247, h + 1.67, -6.266), (6.828, h + 1.44, -9.75), 58)
    d.vue("gateaux", (6.348, h + 1.67, -8.422), (6.698, h + 1.491, -9.652), 51)
    d.vue("fenetre", (-4.111, h + 1.67, -3.117), (-4.624, h + 1.448, -0.593), 61)


def construire(cle):
    def baie(b, j, i, n, typ):
        if j == 3 and i == 1 and not b:
            return None
        if b == 2 and j == 2 and i in (0, 2):
            return None
        if not b and j == 2 and i == 3:
            return None
        return typ

    b = Metier(
        cle,
        (-6.687, 1.646, -9.916, 1.803),
        haut=(6.261, -0.62, -1.903, 1.761),
        tons=("eac392", "dab17e", "ffe0aa"),
        carrelage=("ac7954", "b07f59", "a67252", "ad7052"),
        couleur=RUBIS,
        hublot=baie,
    )
    d = b.d
    boulange(d, b)
    petrin(d, b)
    the(d, b)
    for niveau in (1, 2):
        for x, z in ((-6.454, -3.633), (-3.776, -7.16), (1.417, -4.314), (6.495, -6.808), (8.178, -9.741)):
            b.lanterne(
                x, z, niveau, force=2.491 if niveau == 1 else 2.339, ton="ffe5ac" if niveau == 1 else "ffcf89"
            )
    return d
