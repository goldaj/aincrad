"""Deux vraies loggias ouvertes. La table reste côté cour, les barreaux côté rue."""

from math import pi
from random import Random

from baies_de_pierre import PATINE, ENDUIT, assises, barreaudage, coupe
from bati_relief import chanfrein
from maillage import BOIS, FER, LAITON, ÉMAIL, GRÈS, PATE, melange
from profils import tour, cintre, voussure
from venelles_plan import SEUILS


def rideau(m):
    # La rue se voit des deux côtés du mur cintré. Un fond sombre demeure
    # au-dessus de la seconde corniche, sous le jour de la loggia.
    g = Random(1391)
    for n, (x, z, b, d, h) in enumerate(SEUILS[:9]):
        if n == 5:
            continue
        w = b - x
        t = d - z
        with m.repere(x + w * 0.5, 0.0, z + t * 0.5):
            m.bloc((0, h * 0.5 - 0.321, 0), (w, h + 0.642, t), "aaa386", GRÈS)
            if n == 4:
                m.bloc((0, h + 0.012, 0), (w + 0.11, 0.108, t + 0.024), "d0be96", GRÈS)
            if n < 9 and n != 8:
                with m.repere(-w * 0.5, 0, 0, a=pi * 0.5):
                    assises(m, t, h, ENDUIT, g)
                if m.lisible and n in (0, 1, 6, 7):
                    with m.repere(w * 0.5, 0, 0, a=-pi * 0.5):
                        assises(m, t, h, "bdb393", g)
                    m.bloc((0.0, h - 0.158, 0.0), (w + 0.12, 0.21, t + 0.085), "afa684", GRÈS)
    for x, z, b, d, h in [(2.212, -5.192, 5.63, 3.126, 6.73), (2.21, 3.146, 5.906, 12.746, 7.83)]:
        m.bloc(((x + b) * 0.5, h - 0.084, (z + d) * 0.5), (b - x + 0.04, 0.168, d - z), "91876c", GRÈS)
        if m.lisible:
            m.bloc(
                ((x + b) * 0.5, h - 0.194, (z + d) * 0.5), (b - x + 0.25, 0.13, d - z + 0.142), "aca88c", GRÈS
            )
            m.bloc(
                ((x + b) * 0.5, h - 0.29, (z + d) * 0.5), (b - x + 0.14, 0.042, d - z + 0.064), "857c5e", GRÈS
            )
    # Trois ouvertures lobées dans la moitié sud. Cotes communes au
    # dessin de façade, au chemin du retour et à la vue par-dessus la table.
    with m.repere(2.234, 0.0, 8.955, a=pi * 0.5):
        h = 1.212
        t = 1.436
        m.bloc((-0.963, 0.5 * h - 0.314, -0.163), (9.536, h + 0.628, 0.326), "878363", GRÈS)
        m.bloc((-0.963, h - 0.055, -0.126), (9.531, 0.079, 0.495), "cac1a3", GRÈS)
        for z, w in [(-3.97, 3.66), (2.408, 2.676)]:
            m.bloc((z, (7.722 + h) * 0.5, -0.163), (w, 7.722 - h, 0.326), "aaa281", GRÈS)
            with m.repere(z):
                assises(m, w, 3.172, ENDUIT, g, bas=h)
        for i in (-3, -1, 1):
            with m.repere(i * 0.535, h):
                arc = coupe(m, 0.821, t, "lobe")
                cintre(m, arc, 1.07, 6.471, 0.0, -0.248, "b6ad92", GRÈS, voute="555247")
                if m.lisible:
                    voussure(m, arc, 0.014, 0.025, "978d74", GRÈS, n=6)
                    voussure(m, arc, -0.254, 0.032, "6e6453", GRÈS, n=6)
                barreaudage(m, 0.816, t, "ovale", "37363c", -0.174, 0.008)
        # Reprise entre les baies et le dernier pan de mur.
        # Les remplissages s'arrêtent aux deux jambages extérieurs.
        if m.lisible:
            with m.repere(-0.954):
                assises(m, 9.362, 7.667, "c9c4a4", g, bas=3.176)
            with m.repere(-0.939):
                assises(m, 9.482, 1.133, "c4bb95", g)
            for x in (-5.621, -2.899, 3.422):
                m.bloc((x, 3.6, 0.063), (0.187, 7.2, 0.131), "978c74", GRÈS)
            for y, e in [(3.244, 0.086), (4.987, 0.216), (5.143, 0.047), (7.397, 0.127)]:
                m.bloc((-0.996, y, 0.083), (9.488, e, 0.198), "bab493", GRÈS)
    for z, b, t in ((-4.9, 2.861, 6.62), (3.452, 12.709, 4.163)):
        # Plafonds sur poutres, avec débord au retour extérieur.
        m.bloc((4.175, t - 0.065, (b + z) * 0.5), (3.267, 0.128, b - z), "79644b", BOIS)
        for i in range(6):
            m.bloc((4.167, t - 0.185, z + (i + 0.237) * (b - z) / 6), (3.251, 0.139, 0.161), "5c4435", BOIS)
    with m.repere(2.212, 0, -1.016, a=pi * 0.5):
        # Le meneau est visible des trois côtés. Un même bloc tourne à
        # l'angle pour que chaque joint continue dans la profondeur.
        if m.pres:
            chant = Random(1347)
            m.bloc((1.334, 3.262, -0.187), (0.338, 3.932, 0.329), "665c4a", GRÈS)
            hauteurs = (1.29, 1.601, 2.013, 2.587, 3.146, 3.827, 4.358, 4.82, 5.263)
            for i, (pied, tete) in enumerate(zip(hauteurs, hauteurs[1:])):
                ton = chant.choice(("b4ad86", "bdb58a", "afa77f", "b5a981"))
                saillie = chant.uniform(-0.002, 0.008)
                chanfrein(
                    m,
                    (1.334, (pied + tete) * 0.5, -0.187),
                    (0.378 + saillie, tete - pied - 0.012, 0.38 + 0.25 * saillie),
                    ton,
                    GRÈS,
                    2 if i % 3 else 0,
                    chant.uniform(0.012, 0.021),
                )
        else:
            m.bloc((1.334, 3.272, -0.187), (0.384, 3.961, 0.374), "8d8061", GRÈS)
        for x, w in [(-3.413, 0.903), (3.65, 0.498)]:
            m.bloc((x, 3.934, -0.187), (w, 5.246, 0.374), "8e8368", GRÈS)
            with m.repere(x):
                assises(m, w, 6.551, ENDUIT, g, bas=1.357)
                if m.pres:
                    with m.repere(0.0, 0.0, -0.374, a=pi):
                        assises(m, w, 5.201, ENDUIT, g, bas=1.331, haut=0.313)
                    with m.repere(0.5 * w, 0.0, -0.187, a=-0.5 * pi):
                        assises(m, 0.374, 5.208, ENDUIT, g, bas=1.345, haut=0.347)
        m.bloc((0.0, 5.934, -0.186), (7.731, 1.292, 0.372), "aea488", GRÈS)
        with m.repere(0.0):
            assises(m, 7.61, 6.568, "c7bd97", g, bas=5.273)
        for z in (-0.12, -0.295):
            m.bloc((0.0, 5.267, z), (7.648, 0.15, 0.289), "c1b893", GRÈS)
        # Le meneau laisse six fers dans la baie sud. L'appui avance
        # davantage sous les ferrures côté loggia que côté rue.
        for a, b, n in ((-2.962, 1.142, 18), (1.526, 3.401, 7)):
            ecarts = (0, -0.027, -0.005, 0.023, 0.019, 0.012, -0.017, 0) if n == 7 else (0,) * (n + 1)
            axes = [a + (b - a) * j / n + ecarts[j] for j in range(n + 1)]
            for i in range(1, n):
                u = axes[i]
                m.fut(
                    (u, 1.349, -0.191),
                    (u, 5.234, -0.191),
                    0.0216 if n == 7 else 0.0178,
                    0.0216 if n == 7 else 0.0178,
                    PATINE,
                    FER,
                    m.echelle(14, 7, 4),
                    cap=False,
                )
                if m.pres:
                    for y in (1.418, 5.112):
                        m.fut((u, y, -0.191), (u, y + 0.076, -0.191), 0.039, 0.028, "474737", FER, 8)
            m.bloc(((a + b) * 0.5, 2.885, -0.235), (b - a, 0.425, 0.282), "a9a385", GRÈS)
            m.bloc(((a + b) * 0.5, 3.094, -0.242), (b - a, 0.103, 0.327), "988665", GRÈS)
            if m.pres:
                for i in range(0, n):
                    u, v = axes[i : i + 2]
                    decalage = 0.017 if i > 0 else 0.0
                    suivant = 0.017 if i + 1 < n else 0.0
                    du = v - u + suivant - decalage
                    chanfrein(
                        m,
                        ((u + v + decalage + suivant) * 0.5, 3.145, -0.237),
                        (du - 0.005, 0.028, 0.362),
                        g.choice(("dad4a7", "c7bc91", "ccc59d")),
                        GRÈS,
                        0,
                        0.005,
                    )
                    if i:
                        m.couronne(u, 3.163, -0.191, 0.031, 0.012, PATINE, FER, 10)
            with m.repere((a + b) * 0.5, z=-0.093):
                assises(m, b - a, 3.039, "b2a987", g, bas=2.677)
            m.bloc(((a + b) * 0.5, 1.947, -0.198), (b - a, 0.037, 0.05), "34382e", FER)
        with m.repere(0.0):
            assises(m, 7.688, 1.291, "aba483", g)
        m.bloc((-0.017, 5.191, 0.046), (7.69, 0.096, 0.117), "8e866b", GRÈS)


def dos(m, x, z, a, teinte):
    with m.repere(x, 0.0, z, a):
        for s in (-1, 1):
            for k in (-1, 1):
                m.poutre((s * 0.19, 0.01, k * 0.17), (s * 0.153, 0.627, k * 0.145), 0.043, teinte)
            m.poutre((s * 0.168, 0.558, -0.174), (s * 0.182, 1.369, -0.246), 0.046, teinte)
            m.boule((s * 0.182, 1.372, -0.246), (0.028, 0.031, 0.028), "af7841", LAITON, 8, 4)
        m.bloc((0, 0.617, 0.0), (0.411, 0.061, 0.359), teinte, BOIS)
        for i in range(-2, 3):
            m.poutre((i * 0.063, 0.644, -0.168), (i * 0.063, 1.301, -0.238), 0.036, teinte, BOIS, 0.024)
        for y in (1.095, 1.221, 1.298):
            m.bloc((0, y, -0.231), (0.334, 0.076, 0.035), teinte, BOIS)


def taverne(m):
    # Le rebord déborde vers l'intérieur. Les objets posés dessus restent en
    # deçà de la silhouette de la baie, même depuis l'autre côté de la rue.
    m.bloc((2.988, 1.184, 8.965), (0.844, 0.067, 1.338), "634334", BOIS)
    m.bloc((3.189, 0.561, 9.0), (0.276, 1.121, 1.181), "4f3e32", BOIS)
    if not m.lisible:
        return
    g = Random(616)
    for i in range(9):
        m.bloc(
            (3.344, 0.553, 8.444 + i * 0.139),
            (0.051, 1.171, 0.134),
            g.choice(("574034", "5e4536", "664938")),
            BOIS,
        )
    m.bloc((3.364, 1.118, 8.963), (0.089, 0.078, 1.322), "694636", BOIS)
    m.bloc((2.753, 1.156, 8.253), (0.405, 0.082, 0.791), "3b2b26", BOIS)
    if not m.pres:
        return
    dos(m, 2.973, 9.96, 0.26, "534032")
    dos(m, 2.924, 7.904, 2.867, "654838")
    for x, z, k, ton in (
        (2.678, 9.361, 0.721, "849091"),
        (2.674, 9.294, 0.49, "b79559"),
        (2.698, 9.213, 0.658, "829488"),
        (2.654, 9.435, 0.678, "637778"),
    ):
        profil = [
            (y * k, r * k)
            for y, r in [
                (0, 0.02),
                (0.008, 0.028),
                (0.05, 0.037),
                (0.095, 0.04),
                (0.101, 0.038),
                (0.101, 0.034),
                (0.023, 0.021),
            ]
        ]
        tour(m, (x, 1.218, z), profil, ton, ÉMAIL, 17)
        m.fut((x, 1.232, z), (x, 1.289 * k + 1.23 * (1.0 - k), z), 0.016 * k, 0.03 * k, "4d2b24", PATE, 16)
    for x, z, k, teinte in ((2.692, 9.499, 0.786, "31512e"), (2.756, 9.433, 0.638, "5c2c27")):
        tour(
            m,
            (x, 1.217, z),
            [
                (k * y, k * r)
                for y, r in (
                    (0, 0.051),
                    (0.016, 0.052),
                    (0.146, 0.051),
                    (0.172, 0.046),
                    (0.205, 0.021),
                    (0.23, 0.021),
                    (0.238, 0.024),
                    (0.251, 0.021),
                    (0.247, 0.016),
                    (0.225, 0.016),
                )
            ],
            teinte,
            ÉMAIL,
            18,
        )
        m.fut((x, 1.217 + 0.23 * k, z), (x, 1.217 + 0.269 * k, z), 0.014 * k, 0.017 * k, "ba8443", BOIS, 10)
    # Registre ouvert, départ d'une ficelle et fermoirs de laiton.
    with m.repere(2.691, 1.25, 8.462, a=0.071):
        for s in (-1, 1):
            m.bloc((0.0, -0.031, s * 0.119), (0.312, 0.015, 0.239), "592f2b", BOIS)
            m.bloc((0.0, -0.009, s * 0.116), (0.294, 0.031, 0.224), "beaa8a", PATE)

            def tranche(j):
                z = s * (0.002 + j * 0.032)
                y = 0.01 + 0.018 * (1.0 - ((j - 3.1) / 3.562) ** 2)
                return (-0.146, y, z), (0.146, y, z)

            for j in range(7):
                a, b = tranche(j)
                c, d = tranche(j + 1)
                m.face([a, c, d, b][::s], "b4a893", PATE)
                for u, v in ((a, c), (d, b)):
                    m.face([u, v, (v[0], 0.003, v[2]), (u[0], 0.003, u[2])], "a29776", PATE)
                if 0 < j < 6:
                    for k in range(7):
                        x = k * 0.031 - 0.105
                        m.face(
                            [
                                (x, a[1] + 0.0007, a[2]),
                                (x, c[1] + 0.0007, c[2]),
                                (x + 0.0018, c[1] + 0.0007, c[2]),
                                (x + 0.0018, a[1] + 0.0007, a[2]),
                            ],
                            "6d624a",
                            PATE,
                        )
            m.bloc((0.066, -0.019, s * 0.237), (0.062, 0.019, 0.018), "a77a31", LAITON)
        m.courbe(
            [(0.021, 0.04, 0.0), (0.146, 0.022, 0.03), (0.172, -0.04, 0.052), (0.173, -0.103, 0.057)],
            0.004,
            "61342e",
            BOIS,
            n=6,
        )
    for z in (8.368, 9.512):
        m.bloc((2.754, 0.549, z), (0.078, 1.16, 0.077), "624938", BOIS)
        m.fut((2.754, 0.116, z), (2.754, 0.148, z), 0.058, 0.061, melange("ac8849", 0.759), LAITON, 8)
