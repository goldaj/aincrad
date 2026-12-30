"""Aménagement au sol commun au seuil et à la vue par les fenêtres du logis."""

from math import sin, cos, pi, sqrt
from maillage import BOIS, GRÈS, LAITON, CHAUME, LIMBE
from jardins_logis import fruitier, gerbe, repos
from profils import tour, cercle
from mobilier_interieur import CHENE, NOYER, BRONZE, OR
from objets_logis import futaille, foin, caissette, panier
from charpente_logis import CIDRE, PIERRE
from lointain_logis import auvent
from bati_charroi import roue
from bati_bourgs import toit_contre
from bati_maisons import console
from bati_jardinieres import jardiniere
from fenetres_logis import position, repere, dehors, cour

EMPLACEMENTS = {
    "ferme": ("Ferme_0", 3263, -3335, 0.0, 6.82),
    "grange": ("Grange_0", 3242, -3345, 0.0, 4.274),
    "ecurie": ("Ecurie_0", 3241, -3304, -2.0805, 5.271),
}


def seuil(cle):
    nom, x, z, u, v = EMPLACEMENTS[cle]
    g = position(nom, x, z)
    return g, repere(g, u, v), dehors(g)


def ferme(m, appuis):
    """Coordonnées rapportées à la porte du logement. Laisser dégagé le cône de vue sud-ouest."""
    g = m.r
    with m.repere(0, 0, 0.261):
        for s in (-1, 1):
            with m.repere(x=s * 1.798, z=0.211):
                tour(
                    m,
                    (0, 0, 0),
                    [
                        (0, 0.287),
                        (0.057, 0.318),
                        (0.519, 0.421),
                        (0.581, 0.414),
                        (0.598, 0.453),
                        (0.677, 0.444),
                        (0.682, 0.401),
                        (0.579, 0.382),
                    ],
                    "ac623e",
                    GRÈS,
                    17,
                )
                for k in range(2):
                    cercle(m, (0, 0.516 + 0.081 * k, 0), 0.424, 0.011, "e7d59e", GRÈS, 19, frontal=False)
                m.fut((0, 0.611, 0), (0, 0.634, 0), 0.407, 0.404, "442e24", BOIS, 16)
                for j in range(22):
                    t = j * 2.4
                    r = 0.336 * sqrt(j / 22)
                    gerbe(
                        m,
                        (sin(t) * r, 0.613, cos(t) * r),
                        g.choice(("e19927", "ffb633", "cf5837", "fff2a1")),
                        g.uniform(0.24, 0.541),
                    )
                appuis.fut(
                    (s * 1.798, 0.005, 0.472), (s * 1.798, 0.768, 0.472), 0.413, 0.421, "6a6344", GRÈS, 10
                )
            for i in range(3):
                with m.repere(x=s * (3.664 + i * 1.037), y=0.018, z=0.662):
                    if i == 0:
                        panier(m, 0.247, 0.322, teinte="ad7443")
                    elif i == 1:
                        caissette(m, 0.881, 0.451, 0.705, ferme=False)
                    else:
                        futaille(m, 0.819, 0.298, cercles="4a4643")
            appuis.bloc((s * 4.734, 0.327, 0.932), (2.801, 0.648, 0.834), "513429", BOIS)
        with m.repere(-2.218, 0.899, 1.722, a=-pi * 0.291):
            roue(m, 1)
        m.bloc((0, 2.964, 0.212), (2.648, 0.224, 0.117), NOYER, BOIS)
        for i in range(-4, 5):
            m.disque(i * 0.276, 2.968, 0.279, 0.017, OR, LAITON, 8)
    for x, z, h, r, tons, fruits in [
        (-14.423, 7.397, 6.326, 3.219, ("4f7934", "699033", "96ac4c"), ("d14725", "b64720")),
        (14.137, 11.156, 7.144, 3.931, ("6b8c2f", "b7bc4c", "769638"), ("e88f34", "eac452")),
        (11.446, 28.511, 5.581, 2.723, ("678439", "8c9a38", "b0b050"), ("efc44d", "dfb439")),
    ]:
        fruitier(m, appuis, x, 0.032, z, hauteur=h, rayon=r, tons=tons, fruits=fruits)
        for i in range(75):
            a = i * 2.4
            t = 0.522 + sqrt(i / 74.0) * 2.247
            gerbe(
                m,
                (x + t * sin(a), 0.024, z + t * cos(a)),
                g.choice(("f0db89", "e79434", "ad546d", "7d75af")),
                g.uniform(0.15, 0.43),
                5,
            )
    repos(m, appuis, 12.213, 0.022, 10.395, pi * 1.106, 2.182)
    # Piles de l'entrée, puis le passage se divise vers les deux dépendances.
    for j in range(28):
        z = 0.55 + j * 0.536
        u = -0.034 * max(0.0, z - 5.984) ** 2
        for i in (-1, 0, 1):
            if j > 16 and i and g.random() < 0.54:
                continue
            with m.repere(u + i * 0.712, 0.0, z, a=g.uniform(-0.041, 0.033)):
                m.taille_douce(
                    (0, -0.013, 0.0),
                    (0.677, 0.057, 0.509),
                    g.choice(("ae9675", "aa9070", "ae9471", "bca27b")),
                    GRÈS,
                    k=1,
                    coupe=0.047,
                )
    # Carré de simples surélevé, pousses, étiquettes et perches de haricot.
    for j in range(3):
        x, z = 11.888, 16.428 + j * 1.693
        with m.repere(x, 0, z):
            m.bloc((0, 0.119, 0), (5.618, 0.279, 1.024), "684531", GRÈS)
            appuis.bloc((x, 0.128, z), (5.724, 0.316, 1.11), "765038", BOIS)
            for s in (-1, 1):
                m.bloc((0, 0.153, s * 0.529), (5.757, 0.306, 0.086), NOYER, BOIS)
                m.bloc((s * 2.843, 0.153, 0.0), (0.087, 0.307, 1.131), CHENE, BOIS)
                for k in (-1, 0, 1):
                    m.bloc((k * 2.665, 0.18, s * 0.603), (0.124, 0.474, 0.083), CIDRE, BOIS)
            for i in range(23):
                for s in (-1, 1):
                    u = (i - 11) * 0.227
                    v = s * 0.244 + g.uniform(-0.059, 0.063)
                    gerbe(m, (u, 0.251, v), ("db6651", "cfcb85", "9783af")[j], g.uniform(0.218, 0.51), 6)
            m.taille_douce((-2.295, 0.607, 0.487), (0.052, 0.798, 0.049), CHENE, BOIS)
            m.bloc((-2.295, 0.897, 0.491), (0.39, 0.19, 0.093), CIDRE, BOIS)
            for k in range(j + 1):
                m.disque(-2.377 + k * 0.085, 0.891, 0.546, 0.024, "efd8aa", GRÈS, 7)
    for j in range(923):
        x, z = g.uniform(-15.2, 17.332), g.uniform(1.393, 29.71)
        if (
            abs(x + 0.027 * max(0, z - 5.984) ** 2) < 1.747
            or (x < -4 and z > 10)
            or (x > 8 and 14 < z < 23)
            or z < 3.41
        ):
            continue
        y = g.uniform(0.106, 0.262)
        t = g.choice(("91a53c", "8a9528", "657735", "b4b04a"))
        for k in range(3):
            m.face(
                [
                    (x - 0.033, 0.019, z),
                    (x + 0.032, 0.016, z),
                    (x - 0.142 + 0.144 * k, y, z + 0.077 * sin(k * 2.7 + j)),
                ],
                t,
                LIMBE,
            )
        if j % 11 == 0:
            gerbe(m, (x, 0.011, z), g.choice(("fffacb", "dfc545", "bf5247", "687eb1")), y + 0.116)


def grange(m, appuis):
    for k in (-1, 1):
        u = k * 4.327
        with m.repere(u, 0.007, 0.721):
            if k < 0:
                foin(m, 2.111, 1.144, 0.694)
                with m.repere(y=0.693, a=0.004):
                    foin(m, 1.882, 1.138, 0.551)
            else:
                caissette(m, 1.712, 0.619, 0.874)
                with m.repere(0.36, 0.627, 0.0):
                    panier(m, 0.282, 0.312, charge="linge")
                with m.repere(-0.41, 0.626, 0.033):
                    panier(m, 0.241, 0.266, anse=False)
        appuis.bloc((u, 0.513, 0.721), (2.08, 1.021, 1.112), "876135", BOIS)
    with m.repere(-5.877, 0.912, 0.633, a=0.217):
        roue(m, 1)
    with m.repere(4.671, 0.003, 1.936):
        futaille(m, 0.835, 0.336, ferme=False)
    appuis.fut((4.671, 0, 1.936), (4.671, 0.842, 1.936), 0.356, 0.356, "6b4324", BOIS, 11)


def ecurie(m, appuis):
    # Le deuxième box, et non le poteau médian, sert de porte au passage de service.
    for i in (-1, 1, 2):
        u = 4.161 * i
        with m.repere(u, 0.019, 0.552):
            if i < 2:
                m.taille_douce((0, 0.414, 0.0), (2.718, 0.647, 0.67), CIDRE, BOIS, coupe=0.046)
                m.bloc((0, 0.761, 0), (2.492, 0.071, 0.541), "a08341", CHAUME)
                for s in (-1, 1):
                    m.bloc((s * 1.364, 0.426, 0.0), (0.107, 0.837, 0.753), NOYER, BOIS)
                    m.bloc((0, 0.779, s * 0.336), (2.777, 0.119, 0.099), NOYER, BOIS)
                for j in range(82):
                    p = m.r.uniform(-1.236, 1.236)
                    m.poutre(
                        (p, 0.762, 0.106),
                        (p + 0.114, m.r.uniform(0.81, 1.113), m.r.uniform(-0.291, 0.31)),
                        0.018,
                        "d6b455",
                        CHAUME,
                    )
            else:
                foin(m, 2.608, 1.026, 0.793)
        appuis.bloc((u, 0.433, 0.552), (2.763, 0.866, 0.84), "c09662", BOIS)
    for k in (-1, 1):
        t = k * 1.649
        with m.repere(t, 1.841, 0.19):
            m.bloc((0, 0, 0), (0.134, 0.996, 0.128), NOYER, BOIS)
            cercle(m, (0, 0.21, 0.091), 0.127, 0.026, BRONZE, LAITON, 15)
            for j in range(4):
                cercle(m, (0, -0.041, 0.167 + j * 0.033), 0.277, 0.021, "96612c", BOIS, 25)


def horizon(d, cle):
    """Le terrain distant est un décor d'arrière-plan, les bâtiments au premier plan restent géoréférencés."""
    g, _, _ = seuil(cle)
    ouvrages = []
    for nom, (piece, x, z, u, v) in EMPLACEMENTS.items():
        ouvrages.append((nom, position(piece, x, z), u, v))
    cour(
        d,
        g,
        rayon=90.0,
        banques=["vallee"],
        attendus=[c[0] for k, c in EMPLACEMENTS.items() if k != cle],
        ouvrages=ouvrages,
    )
    m = d.lot("Perspective", "Abords")
    if cle == "ferme":
        toit_contre(m, 0, 3.962, 0, 22.214, 3.011, 0.773, "rouge", NOYER)
        console(m, 0, 4.052, 0.152, 6.151, 1.098)
        for s in (-1, 1):
            jardiniere(m, s * 1.432, 5.013, 1.279, 2.474, "bc2f4d")
        for xx in (-9.784, -2.613, 2.613, 9.784):
            m.bloc((xx, 1.49, 2.37), (0.238, 3.546, 0.24), CHENE, BOIS)
            m.bloc((xx, 0.292, 2.37), (0.413, 0.796, 0.447), PIERRE, GRÈS)
            for s in (-1, 1):
                m.poutre((xx, 2.127, 2.37), (xx + s * 0.936, 3.124, 2.37), 0.189, NOYER)
            m.lanterne(xx, 2.365, 2.53)
        m.bloc((0, 3.179, 2.37), (21.201, 0.248, 0.251), NOYER, BOIS)
    elif cle == "grange":
        auvent(m, 14.974, 3.142, 2.622, 0.0, (-6.341, 6.341))
    else:
        auvent(m, 17.73, 2.978, 1.941, 2.0805, [2.0805 + 4.161 * j for j in range(-2, 3)])
    # Les trois bâtiments partagent le même relief de la vallée et les mêmes ombres portées.
    d.plan["abords"]["lots"]["seuils_001/fond_vallee"] = {
        "FondVallee_0": [[1.0, 0.0, 0.0, 3255.0, 0.0, 1.0, 0.0, g[7], 0.0, 0.0, 1.0, -3322.0]]
    }
    d.plan["abords"]["ombres"] = [
        [3263.0, -3335.0, 12.396, 7.043],
        [3242.0, -3345.0, 7.466, 4.383],
        [3241.0, -3304.0, 5.214, 8.851],
        [3248.27, -3315.42, 2.964, 1.724],
        [3252.38, -3306.19, 1.193, 1.236],
        [3256.47, -3304.91, 0.854, 0.842],
        [3268.39, -3317.89, 0.831, 0.778],
        [3248.577, -3320.783, 1.58, 1.278],
    ]
