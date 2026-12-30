"""Rue du marché. Deux vues convergent vers la même tour et les mêmes commerces."""

from math import cos, sin, pi, tau
from random import Random

from bati_formes import IVOIRE, ASSISE, FER_NOIR
from halle_plan import SOL, TOUR, MAISONS
from maillage import BOIS, GRÈS, FER, LAITON, PATE, melange
from profils import tour


def niveau(z):
    return 0.023 - 0.00125 * z


def rue(m):
    """Chaussée en pente. Au premier plan les joints ouverts découvrent le lit."""
    xl, xr, z0, z1 = SOL

    def dalle(a, b, c, d, ton, y=0.0, t=0.0):
        q = [
            (a + t, niveau(c) + y, c + t),
            (a, niveau(d) + y, d - t),
            (b - t, niveau(d) + y, d),
            (b, niveau(c) + y, c),
        ]
        m.face(q, ton, GRÈS, [(x / 2.7, z / 2.7) for x, _, z in q])

    dalle(xl, xr, z0, z1, "cfb994" if not m.pres else "746454")
    if not m.pres:
        return
    g = Random(31121)
    z = z0
    while z < z1:
        v = min(z + g.uniform(0.268, 0.387), z1)
        x = xl
        while x < xr:
            u = min(x + g.uniform(0.41, 0.718), xr)
            if u - x > 0.045 and v - z > 0.035:
                clair = g.random()
                teinte = g.choice(("dcc7aa", "d0bfa5", "c8b296", "bab29e", "e3d3b6", "d8c29f", "ded5bb"))
                dalle(
                    x + 0.004,
                    u - 0.002,
                    z + 0.002,
                    v - 0.003,
                    melange(teinte, 0.887 + clair * 0.167),
                    0.005 + clair * 0.006,
                    g.uniform(-0.002, 0.021),
                )
            x = u
        z = v


def appareil(m, w, h, ton, g, ouverture=False):
    """Assises calées à la corniche, joints plus minces sur les parties piétonnes."""
    if not m.pres:
        return
    haut = -0.04
    while haut < h - 0.015:
        bas = haut
        haut = min(h, bas + g.uniform(0.176, 0.277))
        x = -w * 0.5
        while x < w * 0.5 - 0.021:
            fin = min(x + g.uniform(0.283, 0.592), w * 0.5)
            if fin - x > 0.028:
                a, b = x + 0.003, fin - 0.003
                j, k = bas + 0.004, haut - 0.003
                p = g.choice((ton, ton, ton, "e2c9b3", "e2d0b1", "edd8af", "e9d8bd", "d7bda0"))
                s = g.uniform(0.76, 1.04)
                col = melange(p, s)
                v = g.uniform(0.005, 0.011)
                if ouverture and a < 1.53 and b > -1.53 and j < 4.2:
                    if b < -1.465:
                        a, b = a, -1.47
                    elif a > 1.46:
                        a, b = 1.48, b
                    else:
                        x = fin
                        continue
                m.face(
                    [(a, j, v), (b, j, v), (b, k, v), (a, k, v)],
                    col,
                    GRÈS,
                    [(a / 2, j / 2), (b / 2, j / 2), (b / 2, k / 2), (a / 2, k / 2)],
                )
            x = fin


def baie(m, x, y, z, w, h, *, arc=True, barres=0, tons="9c8572", vitrine=False):
    """Baie du marché, vitrage obscur sous feuillure et minces barreaux."""
    r = w * 0.5
    k = h - r if arc else h
    l = 0.076 if w > 0.52 else 0.05
    with m.repere(x, y, z):
        vitre = "101219" if not vitrine else "1a2220"
        m.panneau((0, k * 0.5, 0.014), (w, 0, 0), (0, k, 0), vitre, PATE)
        if arc:
            n = m.echelle(16, 10, 6)
            m.face([(r * cos(i * pi / n), k + r * sin(i * pi / n), 0.014) for i in range(n + 1)], vitre, PATE)
        if not m.lisible:
            return
        m.bloc((0, -0.038, 0.052), (w + 0.171, 0.079, 0.185), melange(tons, 0.81), GRÈS)
        if arc:
            m.arc(0, k, 0.032, r, l, 0.139, tons, GRÈS, segments=m.echelle(11, 7, 5))
        else:
            m.bloc((0, h + l * 0.5, 0.042), (w + 2 * l, l, 0.117), tons, GRÈS)
        for signe in (-1, 1):
            m.bloc((signe * (r + l * 0.5), 0.5 * k, 0.031), (l, k, 0.132), tons, GRÈS)
        if barres and m.pres:
            col = "77766d" if barres >= 7 else "604843"
            e = 0.009 if barres >= 7 else 0.018
            for i in range(1, barres + 1):
                a = w * i / (barres + 1) - r
                m.fut((a, 0.0, 0.057), (a, k, 0.057), e, e, col, FER, 6, cap=False)
            m.fut((-r, k - 0.017, 0.061), (r, k - 0.017, 0.061), 0.014, 0.014, col, FER, 7, cap=False)
            if vitrine:
                for j in range(1, 6):
                    a = k * j / 6.0
                    m.bloc((0, a, 0.063), (w, 0.013, 0.018), "705c45", FER)
        elif barres or h > 0.916:
            for j in range(2 if barres else 1):
                m.bloc((0, k - 0.021 - j * k * 0.49, 0.057), (w, 0.036, 0.038), "534b43", FER)


def couronnement(m, x, y, z, w, d, creneau, ton):
    """Le dernier lit peut devenir une crête ajourée, ou une rive de brique."""
    m.bloc((x, y + 0.018, z), (w + 0.134, 0.135, d + 0.144), ton, GRÈS)
    if not m.lisible:
        return
    m.bloc((x, y - 0.122, z), (w + 0.062, 0.093, d + 0.069), melange(ton, 0.85), GRÈS)
    if not creneau:
        m.bloc((x, y + 0.111, z), (w + 0.161, 0.088, d + 0.173), "aa5a42", GRÈS)
        return
    for j in range(4):
        a, b = (w, d) if j % 2 == 0 else (d, w)
        n = max(1, int(a / 0.396))
        with m.repere(x, y, z, j * pi / 2):
            for i in range(n):
                xx = a * ((i + 0.5) / n - 0.5)
                m.bloc((xx, 0.223, b * 0.5 - 0.109), (0.208, 0.302, 0.187), ton, GRÈS)
                if m.pres:
                    m.bloc((xx, 0.382, b * 0.5 - 0.109), (0.214, 0.046, 0.204), melange(ton, 1.076), GRÈS)


def pignon(m, L, h, k, ton, seuil=False, dernier=False):
    # Le rythme des boutiques s'interrompt aux portes et aux verrières.
    linteau = "ac846d" if k in (0, 2) else "c3ad89"
    haut = h - 0.42
    rang = h > 6.0 or k in (0, 3)
    if rang:
        n = max(2, int(L / 1.125))
        for i in range(n):
            x = L * ((i + 0.5) / n - 0.5)
            if dernier and 1.94 > abs(x):
                continue
            baie(m, x, haut - 1.153, 0, 0.412 if k == 1 else 0.466, 1.154, barres=0, tons=linteau)
    if dernier:
        return
    if seuil:
        for i in range(max(1, int(L / 2.0))):
            x = -0.5 * L + 0.93 + i * 2.013
            if x + 0.756 > L * 0.5:
                break
            if i:
                baie(m, x, 1.19, 0, 0.813, 1.539, barres=4, tons=linteau)
            else:
                baie(m, x, 0.014, 0, 1.246, 2.525, tons=linteau)
                m.bloc((x, 1.018, 0.034), (1.205, 2.06, 0.045), "583a2e", BOIS)
                if m.pres:
                    for yy in (0.267, 1.646):
                        m.bloc((x, yy, 0.084), (1.174, 0.083, 0.061), FER_NOIR, FER)
                    m.boule((x + 0.434, 1.05, 0.142), (0.065, 0.065, 0.057), "c59859", LAITON, 8)
    if m.pres:
        for signe in (-1, 1):
            for i in range(int(h / 0.513)):
                m.bloc(
                    (signe * (L * 0.5 - 0.125), 0.251 + i * 0.513, 0.021),
                    (0.295 if i % 2 else 0.373, 0.504, 0.092),
                    melange(ton, 0.918 + 0.06 * sin(i * 8.15)),
                    GRÈS,
                )


def maison(m, j, s, f, a, b, h, k):
    w = b - a
    d = (11.833 if s < 0 else 11.217) - f
    ton = ("dfc99e", "edd5ac", "e0c3aa", "e5d7c0", "c8b89e")[k]
    with m.repere(f * s, 0.0, (a + b) * 0.5, pi * 0.5 * s):
        m.bloc((0, h * 0.5 - 0.48, -0.5 * d), (w, h + 0.96, d), melange(ton, 0.37 if m.pres else 1.0), GRÈS)
        couronnement(m, 0, h, -0.5 * d, w, d, k in (1, 2) or j in (9, 11), "bc9686" if j == 4 else ton)
        if not m.lisible:
            return
        m.bloc((0, 0.109, 0.008), (w + 0.045, 0.375, 0.104), melange(ton, 0.73), GRÈS)
        # Façade côté rue et face extérieure. En biais les décrochements
        # montrent les retours des chaînes d'angle.
        appareil(m, w, h, ton, Random(j * 4329))
        pignon(m, w, h, k, ton, a < 0.0)
        with m.repere(0, 0, -d, pi):
            appareil(m, w, h, ton, Random(221 + j * 29))
            pignon(m, w, h, k, ton, True)
        for fac in (1, -1):
            if (j == 5 or j == 11) and fac == s or (j in (0, 6) and fac == -s):
                with m.repere(fac * w * 0.5, 0, -d * 0.5, -fac * pi * 0.5):
                    appareil(m, d, h, ton, Random(561 + j * 29))
                    pignon(m, d, h, k, ton, True)
        if j == 11:
            for az in (13.641, 14.971, 16.257):
                t = az - (a + b) * 0.5
                baie(m, t, 1.843, 0, 0.603, 0.711, arc=False, tons="a79674")
                if m.pres:
                    m.bloc((t - 0.271, 2.185, 0.076), (0.037, 0.702, 0.064), "6a583f", BOIS)
                    m.bloc((t, 2.519, 0.076), (0.561, 0.033, 0.066), "81795b", BOIS)
                    m.bloc((t + 0.294, 2.162, 0.097), (0.038, 0.651, 0.194), "574234", BOIS)
        elif j == 10:
            baie(m, 9.986 - (a + b) * 0.5, 1.562, 0, 0.916, 1.503, barres=7, tons="d7bc91")
            if m.pres:
                # La baie touche un retour en pierre reculé devant l'ancrage de la toile.
                m.bloc((w * 0.5 - 0.07, 1.79, -0.67), (0.119, 3.588, 1.401), "b89e79", GRÈS)
        elif j == 5:
            for xx in (-0.661, 0.012, 0.693):
                baie(m, xx, 1.512, 0, 0.388, 0.357, arc=False, tons="c3a17c")
        elif a > 0.0:
            for i in (-1, 1):
                baie(
                    m,
                    i * w * 0.218,
                    1.055 if j == 4 else 0.946,
                    0,
                    0.955,
                    1.582,
                    barres=7,
                    tons="ad946f",
                    vitrine=True,
                )


def beffroi(m):
    """La loggia est ajourée, le fût est maçonné jusqu'au balcon."""
    n = m.echelle(52, 30, 14)
    x, z = TOUR
    calcaire = "e8d1a7"
    m.couronne(x, 3.229, z, 1.327, 7.644, "c1ac89", GRÈS, n)
    m.moulure(x, 0.321, z, 1.421, 0.549, "b49a7c", GRÈS, n)
    tour(
        m,
        (x, 0, z),
        [
            (6.914, 1.367),
            (6.988, 1.383),
            (7.029, 1.411),
            (7.146, 1.417),
            (7.222, 1.529),
            (7.297, 1.522),
            (7.331, 1.444),
            (7.419, 1.455),
            (7.484, 1.309),
        ],
        "d3b491",
        GRÈS,
        n,
    )
    m.couronne(x, 7.503, z, 1.331, 0.154, "976a52", GRÈS, n)
    m.couronne(x, 7.622, z, 1.428, 0.109, "ead8b4", GRÈS, n)
    m.couronne(x, 9.965, z, 1.848, 0.105, "49343c", BOIS, n)
    m.moulure(x, 10.056, z, 1.901, 0.116, "886054", GRÈS, n)
    m.fleche(x, 10.076, z, 1.866, 2.237, "rouge", n)
    m.fut((x, 12.213, z), (x, 12.497, z), 0.044, 0.009, "eace8b", LAITON, 8)
    m.boule((x, 12.328, z), (0.076, 0.097, 0.076), IVOIRE, LAITON, 8)
    # Contraste conservé à distance entre le garde-corps rouge et la galerie à colonnettes.
    m.couronne(x, 8.796, z, 1.104, 2.336, "302734", BOIS, min(n, 32))
    m.couronne(x, 7.89, z, 1.263, 0.421, "792e2a", BOIS, n)
    if not m.lisible:
        return
    for y, r, t in ((7.423, 1.356, 0.033), (7.711, 1.351, 0.059), (8.123, 1.314, 0.038), (8.178, 1.346, 0.046)):
        m.couronne(x, y, z, r, t, "bd8e56", LAITON, n)
    for i in range(52):
        with m.repere(x, 0.0, z, tau * i / 52.0):
            for s in (-1, 1):
                m.poutre((-0.084 * s, 7.751, 1.277), (0.084 * s, 8.128, 1.277), 0.026, "b69059", LAITON, 0.03)
            if m.pres and i % 2 == 0:
                m.bloc((0, 6.785, 1.325), (0.12, 0.231, 0.028), "433533", FER)
                m.bloc((0, 6.938, 1.366), (0.184, 0.046, 0.054), "dfcdb4", GRÈS)
    for i in range(8):
        a = tau * i / 8 - 0.078
        with m.repere(x, 0, z, a):
            m.colonne(0, 1.367, 7.65, 9.354, 0.079, calcaire)
            m.bloc((0, 9.262, 1.365), (0.213, 0.102, 0.241), calcaire, GRÈS)
        with m.repere(x, 0, z, a + pi / 8):
            m.arc(0, 9.246, 1.269, 0.444, 0.133, 0.216, calcaire, GRÈS, 1.17, m.echelle(12, 7, 5))
    if m.pres:
        for i in range(32):
            with m.repere(x, 0, z, i * tau / 32):
                m.poutre((0, 9.723, 1.294), (0, 9.974, 1.87), 0.065, "86533f", BOIS)


def darses(m):
    """La coupole vue en bout de rue dépasse le toit du rempart occidental."""
    for x, z, y, r, h, ton in [
        (-8.171, -5.173, 9.027, 2.44, 2.656, "4c5267"),
        (-5.168, -3.491, 9.147, 1.533, 1.404, "bebac1"),
        (-6.536, -6.871, 8.427, 1.755, 1.862, "535062"),
    ]:
        n = m.echelle(64, 32, 16)
        m.couronne(x, (7.7 + y) * 0.5, z, r * 0.95, y - 7.69, "d2bda6", GRÈS, n)
        m.moulure(x, y, z, r, 0.144, "d9cdb5", GRÈS, n)
        arcs = m.echelle(18, 9, 6)
        meridien = [(h * sin(i * 1.564 / arcs), r * cos(i * 1.564 / arcs)) for i in range(arcs + 1)]
        tour(m, (x, y + 0.051, z), meridien, ton, FER, n, nuance=0.002, doux=0.97)
        m.fut((x, y + h - 0.067, z), (x, y + h + 0.495, z), 0.048, 0.006, FER_NOIR, FER, 8)
        if m.pres:
            for i in range(18):
                with m.repere(x, y - 0.897, z, i * tau / 18):
                    baie(m, 0, 0, r * 0.951, 0.257, 0.759, tons="a9886c")
                    m.colonne(0.214, r * 0.953, -0.051, 0.674, 0.046, "cfbda3")
    for x, z, b, r, s in [(-10.644, -4.947, 8.808, 0.362, 3.925), (-2.851, -4.918, 8.879, 0.378, 2.41)]:
        m.couronne(x, 8.091, z, r, b - 7.518, "9f826f", GRÈS)
        m.moulure(x, b, z, r * 1.193, 0.249, IVOIRE, GRÈS)
        m.fut((x, b + 0.11, z), (x, b + s, z), r * 1.183, 0.008, "525666", FER, m.echelle(18, 12, 8))


def porte(m):
    with m.repere(x=-0.16):
        m.voute(22.33, 2.679, 1.48, 1.281, 5.631, 2.562, "9e8676" if m.pres else "d9c4a4", GRÈS)
        couronnement(m, 0, 5.63, 0, 22.352, 2.565, True, "d8c6ad")
        for a in (0, pi):
            with m.repere(a=a):
                z = 1.281
                if m.lisible:
                    with m.repere(z=z):
                        appareil(m, 22.33, 5.63, "dbcaad", Random(636), True)
                    m.arc(0, 2.679, z + 0.249, 1.456, 0.293, 0.123, "ad6a56", GRÈS, 0.87)
                    for x in (-3.81, -3.124, -2.438):
                        baie(m, x, 4.023, z, 0.312, 0.498, tons="b8a47f")
                    for s in (1, -1):
                        m.bloc((s * 1.547, 1.271, z + 0.087), (0.236, 2.861, 0.258), "bd9179", GRÈS)
                        m.bloc((s * 1.552, 2.668, z + 0.134), (0.41, 0.172, 0.39), "d0beaa", GRÈS)
                        m.bloc((s * 1.544, 0.249, z + 0.127), (0.376, 0.66, 0.369), ASSISE, GRÈS)
                        if m.pres:
                            m.bloc((s * 1.497, 1.505, z + 0.246), (0.081, 2.091, 0.066), "b98972", GRÈS)


def construire(m):
    if m.code == "Bannes":
        from bati_bannes import toiles

        return toiles(m)
    if m.code == "Primeurs":
        from bati_primeurs import boutiques

        return boutiques(m)
    rue(m)
    # Le retour des trois ouvertures s'arrête juste après les cageots.
    m.bloc((6.915, 1.407, 17.386), (8.67, 4.244, 0.793), "736457" if m.pres else "e5ceb0", GRÈS)
    # Le retour est taillé en biais afin de dégager la dernière baie.
    m.face(
        [(2.580, -0.685, 16.989), (2.58, -0.685, 15.937), (2.58, 3.529, 15.937), (2.58, 3.529, 16.989)],
        "756457" if m.pres else "e5ceb0",
        GRÈS,
    )
    m.face([(2.58, 3.529, 15.937), (2.58, 3.529, 16.989), (3.796, 3.529, 16.989)], "cbb494", GRÈS)
    m.face(
        [(2.58, -0.677, 15.937), (3.796, -0.677, 16.989), (3.796, 3.529, 16.989), (2.58, 3.529, 15.937)],
        "736457" if m.pres else "dbc7a8",
        GRÈS,
    )
    with m.repere(6.915, 0, 17.7825):
        appareil(m, 8.67, 3.53, "ebdaa7", Random(112))
    with m.repere(2.58, 0, 16.86, pi / 2):
        appareil(m, 1.844, 3.53, "ded0ac", Random(139))
        for x in (-0.663, -0.03, 0.604):
            baie(m, x, 0.987, 0, 0.333, 1.51, tons="ad9269", barres=1)
    with m.repere(3.188, 0, 16.463, pi + 0.71323):
        appareil(m, 1.605, 3.53, "deca9a", Random(29))
    porte(m)
    beffroi(m)
    darses(m)
    for j, f in enumerate(MAISONS):
        maison(m, j, *f)
