"""Les tours au toit de tuile et les éperons de la dernière promenade du 001.

Le visiteur peut traverser l'arc principal dans les deux sens et rejoindre le
chemin au revers par les poternes. L'extrémité du disque reste indépendante.
"""

from math import cos, sin, tau, pi
from random import Random

from maillage import GRÈS, BLOC, BOIS, FER, LAITON, TUILE, LIERRE
from bati_formes import CALCAIRE, ASSISE, IVOIRE, BRONZE, FER_NOIR
from profils import tour, cercle, cintre, voussure
from front_sud import DEMI, PORTEE

COQUILLE = "dbc6a4"
PARTERRE = "c1b893"
ROSE = "ceb798"
OCRE = "bea589"
CORBEAU = "94836a"
GOUTTE = "7e6443"
SOLAIRE = "d1aa63"
MAT = "755039"
NOYAU = "71685a"


def motif(m, x, y, z, k):
    """Rosace de cuivre à battes alternées au-dessus du passage."""
    with m.repere(x, y, z):
        n = m.echelle(40, 24, 12)
        m.disque(0, 0, 0, 1.81 * k, FER_NOIR, FER, n, 0.15 * k)
        m.disque(0, 0, 0.074 * k, 1.618 * k, "48605c", LAITON, n, 0.113 * k)
        cercle(m, (0, 0, 0.088 * k), 1.693 * k, 0.137 * k, SOLAIRE, LAITON, n, pans=5)
        for i in range(12):
            with m.repere():
                a = tau * i / 12

                def p(d, r, h):
                    return k * (d * cos(a) - r * sin(a)), k * (d * sin(a) + r * cos(a)), k * h

                A = p(0.293, 0, 0.148)
                B = p(0.734, 0.171, 0.179)
                C = p(1.524 if i % 2 == 0 else 1.137, 0, 0.16)
                D = p(0.734, -0.171, 0.179)
                O = p(0.761, 0, 0.382)
                m.face([A, D, O], GOUTTE, LAITON)
                m.face([O, D, C], BRONZE, LAITON)
                m.face([C, B, O], SOLAIRE, LAITON)
                m.face([O, B, A], IVOIRE, LAITON)
        m.disque(0, 0, 0.255 * k, 0.351 * k, SOLAIRE, LAITON, 12, 0.314 * k)


def profil(r, bas, clef, n):
    return [(r, -2.62)] + [(r * cos(a), bas + clef * sin(a)) for a in [pi * i / (2 * n) for i in range(n + 1)]]


def claveaux(m, r, y, h, z, ep, n):
    """Voussoirs réellement extrudés, voussoir d'axe plus haut et plus clair."""
    for i in range(n):

        def coin(t, e, q):
            a = pi * (i + t) / n
            return (r + e) * cos(a), y + (h + e) * sin(a), z + q

        clef = i == n // 2
        l = ep * (1.304 if clef else 1.0)
        av = ep * (0.513 if clef else 0.311)
        q = [(0.013, 0.0), (0.987, 0.0), (0.987, l), (0.013, l)]
        a = [coin(t, e, av) for t, e in q]
        b = [coin(t, e, -0.04) for t, e in q]
        m.face(a[::-1], IVOIRE if clef else (COQUILLE, CALCAIRE, ROSE, CALCAIRE, PARTERRE)[i % 5], GRÈS)
        for j in range(4):
            k = (j + 1) % 4
            m.face([a[j], a[k], b[k], b[j]], ASSISE if j == 0 else OCRE, GRÈS)


def limbes(m, x, z, y, longueur, largeur, graine):
    """Tombée de lierre locale. Les feuilles restent en avant de la pierre."""
    rng = Random(graine)
    if not m.lisible:
        return
    steps = max(3, int(longueur * 1.14))
    for k in range(steps):
        t = k / steps
        b = t * longueur
        a = x + sin(t * 4.11 + graine) * largeur * 0.28
        l = largeur * (1.0 - t * 0.72) * rng.uniform(0.73, 1.26)
        q = z + 0.268 + 0.181 * sin(b * 1.73)
        col = rng.choice(("596439", "88934c", "667f36", "7d8537", "95a655"))
        for j in range(2 if m.pres else 1):
            u = a + (j - 0.39) * 0.46 * l
            bas = y - b - rng.uniform(0.18, 0.72)
            v = q + j * 0.193
            m.face(
                [
                    (u - l * 0.379, bas - 1.11, v + 0.214),
                    (u + l * 0.463, bas - 1.43, v),
                    (u + l * 0.547, bas + 0.528, v + 0.144),
                    (u - l * 0.553, bas + 0.75, v + 0.073),
                ],
                col,
                LIERRE,
                [(0.0, 1.0), (1.0, 1.0), (1.0, 0.0), (0.0, 0.0)],
                vent=0.069,
            )


def lancette(m, x, y, z, h, largeur):
    """Archère en retrait sous un larmier. Évasement et piédroit rapporté."""
    m.bloc((x, y, z + 0.014), (largeur * 1.48, h + 0.412, 0.132), NOYAU, BLOC)
    m.bloc((x, y, z + 0.091), (largeur, h, 0.133), "28282b", FER)
    if not m.lisible:
        return
    for s in (-1, 1):
        m.bloc((x + s * 0.746 * largeur, y, z + 0.175), (0.217, h + 0.427, 0.287), COQUILLE, GRÈS)
    m.bloc((x, y - h * 0.5 - 0.216, z + 0.14), (largeur * 2.15, 0.282, 0.634), ASSISE, GRÈS)
    m.bloc((x, y + h * 0.5 + 0.191, z + 0.164), (largeur * 2.42, 0.337, 0.578), CALCAIRE, GRÈS)
    m.bloc((x, y, z + 0.239), (largeur + 0.074, 0.098, 0.103), BRONZE, LAITON)


def poivriere(m, x, petite=False):
    """Révolution indépendante de chaque tourelle, coyau et cerclage de lauze."""
    k = 0.636 if petite else 1.0
    n = m.echelle(56, 32, 20)

    def f(points, c, mat=GRÈS):
        tour(m, (x, 0, 0), [(a, k * b) for a, b in points], c, mat, n, nuance=0.033, boucher=True)

    f(
        [
            (-3.0, 11.901),
            (1.15, 11.925),
            (1.62, 11.877),
            (2.421, 11.337),
            (10.91, 11.09),
            (14.6, 10.658),
            (38.541, 10.71),
            (43.62, 10.379),
            (65.646, 10.379),
            (67.591, 11.631),
            (69.92, 11.65),
        ],
        COQUILLE,
        BLOC,
    )
    for y, r, t, c in [
        (2.24, 11.93, 0.55, CORBEAU),
        (12.391, 11.437, 0.427, PARTERRE),
        (41.018, 11.735, 1.46, CORBEAU),
        (42.24, 11.858, 0.913, CALCAIRE),
        (65.992, 11.024, 0.615, CORBEAU),
        (68.011, 11.88, 0.386, ROSE),
        (70.163, 12.158, 0.932, CALCAIRE),
    ]:
        f([(y - t * 0.5, r - 0.257), (y - t * 0.354, r), (y + t * 0.353, r), (y + t * 0.5, r - 0.194)], c)
    if m.lisible:
        for i in range(16 if not petite else 10):
            a = tau * (i + 0.5) / (16 if not petite else 10)
            with m.repere(x, 0.0, 0.0, a):
                if i % 2 == 0:
                    lancette(m, 0.0, 25.866, 10.681 * k, 3.911, 0.827 * k)
                if i % 2 == 1:
                    lancette(m, 0.0, 55.678, 10.386 * k, 3.28, 0.627 * k)
                m.bloc((0, 66.284, 10.52 * k), (1.165 * k, 2.624, 1.14 * k), OCRE, BLOC)
                m.bloc((0, 67.375, 10.6 * k), (1.576 * k, 0.417, 1.948 * k), CALCAIRE, GRÈS)
                if m.pres:
                    m.bloc((0, 41.312, 10.998 * k), (0.79 * k, 0.884, 1.386 * k), ASSISE, GRÈS)
                    for h in (3.892, 7.631):
                        m.bloc((0, h, 11.297 * k), (0.777, 0.757, 0.277), CORBEAU, BLOC)
    hauteur = 9.18 if petite else 16.237
    f([(70.23, 11.8), (70.576, 12.362), (70.889, 12.38), (71.37, 11.16)], GOUTTE, BOIS)
    f(
        [
            (70.81, 12.51),
            (71.37, 11.421),
            (72.12, 10.727),
            (71.66 + hauteur * 0.431, 6.466),
            (71.66 + hauteur * 0.806, 2.224),
            (71.66 + hauteur, 0.216),
        ],
        "bc5841",
        TUILE,
    )
    pointe = 71.66 + hauteur
    f(
        [(pointe - 0.66, 1.01), (pointe - 0.282, 0.831), (pointe + 0.17, 0.409), (pointe + 1.141, 0.135)],
        SOLAIRE,
        LAITON,
    )
    if m.lisible:
        for i in range(16 if not petite else 8):
            with m.repere(x, 0, 0, tau * i / (16 if not petite else 8)):
                a = (0.0, 71.42, 11.518 * k)
                b = (0.0, 71.74 + hauteur * 0.431, 6.553 * k)
                c = (0.0, pointe, 0.32 * k)
                m.poutre(a, b, 0.161 * k, "dea076", TUILE)
                m.poutre(b, c, 0.131 * k, "e4936f", TUILE)
        for y, r in [(13.094, 11.14), (40.063, 11.282), (43.127, 11.454), (69.377, 11.954)]:
            cercle(m, (x, y, 0), r * k, 0.131 * k, BRONZE, LAITON, n, frontal=False)


def fronton(m):
    """Le bandeau au-dessus de l'arc reçoit l'ombre du chemin de ronde."""
    r = PORTEE
    y, h = 17.342, 15.684
    z = 9.261
    forme = profil(r, y, h, m.echelle(28, 15, 9))
    cintre(m, forme, 2 * DEMI, 66.34, z, -z, PARTERRE, BLOC, voute=NOYAU)
    for k in (-1, 1):
        m.bloc((0, 66.652, k * 7.761), (102.8, 2.38, 1.772), CALCAIRE, GRÈS)
        m.bloc((0, 67.876, k * 7.761), (103.1, 0.335, 2.301), IVOIRE, GRÈS)
        m.bloc((0, 65.942, k * 8.367), (102.4, 1.48, 2.858), CALCAIRE, GRÈS)
        m.bloc((0, 45.618, k * 9.347), (104.0, 1.824, 2.93), ASSISE, GRÈS)
        m.bloc((0, 46.84, k * 9.347), (103.44, 0.973, 3.319), COQUILLE, GRÈS)
        m.bloc((0, 63.957, k * 9.31), (103.472, 2.839, 2.37), ROSE, BLOC)
        with m.repere(a=pi if k < 0 else 0):
            voussure(m, forme, z + 0.18, 0.946, OCRE, GRÈS, n=m.echelle(10, 6, 4))
            if m.lisible:
                claveaux(m, r + 0.293, y, h + 0.239, z + 0.25, 2.653, 31 if m.pres else 19)
                m.arc(0.0, y, z + 0.272, 19.74, 0.412, 0.397, CALCAIRE, GRÈS, ovale=0.941)
                motif(m, 0.0, 40.411, z + 0.365, 1.39)
                for i in range(-9, 10):
                    m.bloc((i * 4.637, 43.665, 9.492), (1.317, 2.11, 1.62), OCRE, BLOC)
                    m.bloc((i * 4.637, 44.246, 9.742), (1.916, 0.473, 1.791), COQUILLE, GRÈS)
                for i in range(-14, 15):
                    m.bloc((i * 3.249, 61.937, 9.491), (1.637, 1.164, 1.103), OCRE, BLOC)
            for s in (-1, 1):
                m.bloc((s * 18.064, 7.297, 9.31), (3.021, 19.941, 1.431), OCRE, BLOC)
                m.bloc((s * 18.307, 17.146, 9.59), (4.162, 1.117, 2.403), CALCAIRE, GRÈS)
                m.bloc((s * 18.307, 2.261, 9.461), (3.761, 0.827, 1.712), PARTERRE, GRÈS)
                for x, w, u in [(23.373, 3.414, 1.494), (34.54, 4.466, 1.827)]:
                    m.bloc((s * x, 20.291, 9.303), (w, 48.742, u), COQUILLE, BLOC)
                    m.bloc((s * x, 3.017, 9.62), (w + 0.392, 8.86, u + 0.414), ASSISE, BLOC)
                    m.bloc((s * x, 7.321, 9.62), (w + 0.61, 0.821, u + 0.451), CALCAIRE, GRÈS)
                    m.bloc((s * x, 17.381, 9.531), (w + 0.538, 1.511, u + 0.502), PARTERRE, GRÈS)
                    if m.lisible:
                        for a in (8.21, 16.56, 18.469, 39.172, 42.59):
                            m.bloc((s * x, a, 9.708), (w + 0.337, 0.237, u + 0.539), CALCAIRE, GRÈS)
                        m.bloc((s * x, 28.52, 10.177), (w - 0.923, 18.666, 0.58), CORBEAU, GRÈS)
                        m.bloc((s * x, 28.52, 10.376), (w - 1.07, 18.417, 0.277), ROSE, BLOC)
                if m.lisible:
                    for j in (0, 1, 2):
                        lancette(m, s * (6.61 + 14.933 * j), 54.944, 9.328, 4.81, 1.061)
                    for dx in (0, 7.3):
                        lancette(m, s * (28.773 + dx), 12.351, z + 0.045, 2.831, 0.775)
                    m.lanterne(s * 18.621, 4.157, 10.688, 1.997)
                    m.banniere(s * 28.959, 34.839, 10.807, 5.646, 14.541, "557263" if k == 1 else "426772")
                    limbes(m, s * 40.0, 10.981, 46.931, 11.31, 2.73, s * k + 46)
                    limbes(m, s * 38.428, 11.041, 61.988, 9.7, 1.863, s + 37)
                    if m.pres:
                        m.bloc((s * 28.822, 1.52, 9.539), (6.85, 4.324, 0.98), OCRE, BLOC)
                        for j in range(7):
                            m.bloc((s * (26.17 + j * 0.882), 3.699, 9.59), (0.869, 0.184, 1.121), COQUILLE, GRÈS)
                        for i in range(11):
                            a = tau * (i + 0.5) / 22.0
                            m.disque(
                                s * 20.516 * cos(a * 0.5),
                                y + 19.277 * sin(a * 0.5),
                                z + 0.448,
                                0.17,
                                BRONZE,
                                LAITON,
                                10,
                                0.218,
                            )
    # Trois nervures dans l'épaisseur de la voûte, y compris au retour.
    if m.lisible:
        for zz in (-6.14, 0.0, 6.14):
            voussure(m, forme, zz, 0.275, CALCAIRE, GRÈS, n=7)
            for s in (-1, 1):
                m.bloc((s * 16.689, 7.762, zz), (0.666, 18.896, 0.976), ROSE, GRÈS)
                m.bloc((s * 16.603, 17.165, zz), (0.917, 0.926, 1.497), CALCAIRE, GRÈS)
        for s in (-1, 1):
            with m.repere(s * r, 0.0, 0.0, s * pi / 2):
                for x in (-3.051, 3.051):
                    m.lanterne(x, 4.84, 0.517, 1.563)
                    m.bloc((x, 7.768, 0.079), (4.973, 14.977, 0.34), CORBEAU, BLOC)
                    m.bloc((x, 7.827, 0.188), (4.623, 14.657, 0.281), OCRE, GRÈS)
    for s in (-1, 1):
        poivriere(m, s * DEMI)


def rempart(m):
    poterne = m.code in ("FaussePorte", "Retrait")
    if poterne:
        a = profil(5.649, 5.75, 4.982, m.echelle(16, 10, 5))
        cintre(m, a, 93.426, 65.442, 4.142, -4.142, PARTERRE, BLOC, voute=CORBEAU)
    else:
        m.bloc((0, 31.39, 0), (93.38, 68.12, 8.287), PARTERRE if m.code == "Talus0" else "b9ac92", BLOC)
    m.bloc((0, 65.612, 0), (93.528, 0.833, 9.074), CALCAIRE, GRÈS)
    for s in (-1, 1):
        with m.repere(a=pi if s < 0 else 0):
            for h, w, d, c in [
                (62.447, 0.964, 1.233, ASSISE),
                (64.199, 2.599, 1.108, COQUILLE),
                (66.613, 1.776, 1.698, ROSE),
                (67.657, 0.461, 1.99, CALCAIRE),
            ]:
                m.bloc((0.0, h, 3.914), (93.325, w, d), c, GRÈS)
            if poterne:
                voussure(m, a, 4.28, 0.627, COQUILLE, GRÈS, n=m.echelle(9, 6, 4))
                if m.lisible:
                    claveaux(m, 5.85, 5.75, 5.169, 4.358, 1.417, 15)
                    for cote in (-1, 1):
                        m.bloc((cote * 6.387, 1.926, 4.319), (1.789, 7.97, 1.184), OCRE, BLOC)
                        m.bloc((cote * 6.416, 5.826, 4.334), (2.182, 0.816, 1.521), CALCAIRE, GRÈS)
                        m.lanterne(cote * 7.979, 3.511, 4.638, 1.334)
            if not m.lisible:
                continue
            for i in range(-4, 5):
                x = 9.922 * i
                if i % 2:
                    lancette(m, x, 42.63, 4.152, 2.63, 0.694)
                if not i and poterne:
                    continue
                for y, h, prof in [(1.342, 4.779, 0.473), (4.193, 0.488, 0.702), (4.672, 0.274, 0.399)]:
                    m.bloc((x, y, 4.226), (9.872, h, prof), CORBEAU if h > 1 else COQUILLE, BLOC)
                if m.pres and (i + int(s)) % 3 != 0:
                    m.bloc((x, 2.943, 4.589), (1.208, 1.024, 0.362), ASSISE, GRÈS)
                    m.disque(x, 2.935, 4.794, 0.237, BRONZE, LAITON, 10, 0.122)
            for i in range(-11, 12):
                m.bloc((i * 4.121, 61.608, 4.267), (1.678, 0.96, 1.016), OCRE, BLOC)
            for j in range(4):
                x = (-39.76 + 23.476 * j) if m.code.endswith("1") else -29.28 + 22.379 * j
                x += s * 1.601
                limbes(m, x, 4.758, 62.584, 8.6 + 3.174 * ((j + int(s)) % 4), 1.63 + j % 2 * 0.694, int(x * 11))
                if m.pres and abs(x) > 9.7:
                    limbes(m, x + 0.618, 4.912, 8.47 + 2.874 * (j % 3), 7.916, 1.478, 73 + j)


def eperon(m):
    for y, h, w, d, c in [
        (30.82, 67.401, 17.91, 13.293, OCRE),
        (2.32, 8.371, 18.62, 15.718, ASSISE),
        (6.64, 0.866, 18.93, 15.852, COQUILLE),
        (62.586, 1.23, 18.603, 14.31, ASSISE),
        (65.104, 4.226, 18.98, 14.73, ROSE),
        (67.724, 1.098, 19.312, 15.238, CALCAIRE),
    ]:
        m.taille_douce((0, y, 1.157), (w, h, d), c, BLOC if h > 4.5 else GRÈS, coupe=0.703)
    if m.lisible:
        for s in (-1, 1):
            with m.repere(a=pi if s < 0 else 0):
                z = 6.661 + 1.157 * s
                m.bloc((0, 32.27, z), (14.26, 48.875, 0.156), ASSISE, BLOC)
                m.bloc((0, 32.731, z + 0.07), (13.987, 48.758, 0.098), ROSE, BLOC)
                for x in (-7.646, 7.646):
                    m.bloc((x, 32.774, z + 0.087), (0.437, 49.172, 0.271), COQUILLE, GRÈS)
                m.bloc((0, 57.926, z), (15.774, 0.812, 0.755), COQUILLE, GRÈS)
                if m.pres:
                    motif(m, 0.0, 11.144, z + 0.22, 1.193)


def construire(m):
    if m.code == "Vigie":
        fronton(m)
    elif m.code == "Eperon":
        eperon(m)
    elif m.code == "Echauguette":
        poivriere(m, 0.0, True)
    else:
        rempart(m)
