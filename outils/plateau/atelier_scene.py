"""Toiles en relief pour les trois faces d'un prisme et le petit théâtre de Tolbana.

Le peintre travaille dans le plan XY de la baie, face à +Z. Un plan de
couleur peut être réutilisé à plusieurs dimensions. Le volume vient de
la superposition réelle des silhouettes, des cintres et des draperies.
"""

from math import cos, pi, sin, sqrt, tau
from random import Random

from maillage import BOIS, CUIVRE, GRAVURE, LAITON, LAMPE, TOILE, ÉTOFFE, melange

CADRE = "673722"
FILET = "e8b960"
MIEL = "c58932"
CORDE = "deb779"
CUIVRE_VIEUX = "855326"
INDIGO = "25375d"
GARANCE = "a22d36"


def galon(m, ligne, ep, c=FILET):
    m.courbe(ligne, [ep] * len(ligne), c, LAITON, 5)


def astre(m, x, y, z, r, branches=12, ornement=True):
    """Rosace aux rais en alternance, commune au petit fronton et aux vantaux."""
    for j in range(branches):
        a = tau * j / branches

        def p(t, d, h=0):
            return (x + cos(t) * r * d, y + sin(t) * r * d, z + h * r)

        c = p(a, 0.426, 0.114)
        b = p(a, 0.844 if j % 2 else 1.0)
        for k, teinte in ((-1, "dd9134"), (1, "ffdc7f")):
            m.face([p(a + k * 2.302 / branches, 0.279), c, b], teinte, LAITON)
    if ornement:
        m.disque(x, y, z + 0.064 * r, 0.388 * r, "784c2a", CUIVRE, 16, 0.077 * r)
    m.disque(x, y, z + 0.121 * r, 0.31 * r, "ffe79c", LAITON if ornement else LAMPE, 18, 0.063 * r)


def fond(m, x, y, z, w, h, saison, detail=True):
    """Trois sujets peints à la détrempe. Le bourg, les îles au couchant, les étoiles."""
    s = saison % 3
    ciel, clair, disque, lointain, crete, cime, lac, reflet, bois, feuille = (
        ("559cbe", "fee4ae", "fff7ce", "a49c93", "75ac90", "366576", "60a7ad", "f3e5a5", "22444c", "e88d42"),
        ("9d5157", "ffc35f", "fff8c4", "ba655a", "824355", "49283a", "d06a46", "fbc579", "321f38", "ae4650"),
        ("1c2550", "81aec2", "d5faff", "596598", "37406d", "182944", "315c84", "7fc7d7", "15233d", "534363"),
    )[s]

    def p(a, b, n):
        return (x + (a - 0.5) * w, y + b * h, z + 0.00146 * n)

    def face(points, n, ton, mat=TOILE):
        m.face([p(a, b, n) for a, b in points], ton, mat)

    def boite(a, b, u, v, n, c):
        face([(a, b), (u, b), (u, v), (a, v)], n, c)

    rng = Random(s + 49)
    m.face([p(*a, 0) for a in ((0, 0), (1, 0), (1, 1), (0, 1))], clair, TOILE, tons=[clair, clair, ciel, ciel])
    if not detail:
        boite(0, 0, 1, 0.46, 4, crete)
        return
    # Voiles de nuages taillés en lentilles. L'astre reste derrière les branches.
    d = (0.773, 0.41, 0.616)[s]
    m.disque(*p(d, 0.754, 2), min(0.123 * w, 0.101 * h), disque, TOILE, 32, 0.002)
    if s == 2:
        m.disque(*p(d - 0.038, 0.764, 4), min(0.113 * w, 0.099 * h), ciel, TOILE, 30, 0.002)
    for i in range(17 if s != 2 else 47):
        a, b = rng.uniform(0.069, 0.931), rng.uniform(0.553, 0.983)
        dx = min(a, 0.997 - a, 0.12 * rng.uniform(0.133, 1.0) if s < 2 else 0.0044)
        dy = 0.001 + 0.043 * dx if s != 2 else rng.uniform(0.0007, 0.0024)
        if abs(a - d) > 0.151 or abs(0.754 - b) > 0.124:
            face([(a - dx, b), (a - 0.26 * dx, b - dy), (a + dx, b), (a + 0.36 * dx, b + dy)], 5, disque)
    for j, c in enumerate((lointain, crete, cime)):

        def crag(t):
            return (
                0.502
                - j * 0.092
                + 0.043 * sin(7 * t + 2.7 * j + s)
                + 0.038 * sin(13 * t + 1.91 * s + j)
                + 0.024 * cos(26 * t + j * 4.41)
                + 0.003 * cos(157 * t)
            )

        for i in range(31):
            a, b = i / 31, (i + 1) / 31
            face([(a, 0), (b, 0), (b, crag(b)), (a, crag(a))], 6 + j, c)
    boite(0, 0, 1, 0.226, 9, lac)
    for i in range(31):
        a = rng.uniform(0.023, 0.982)
        b = rng.uniform(0.028, 0.218)
        dx = min(a, 0.999 - a, rng.uniform(0.006, 0.069))
        boite(a - dx, b, a + dx, b + 0.002, 10, reflet if i % 4 else crete)
    if s == 0:
        for i in range(7):
            a = 0.319 + i * 0.092
            b = 0.299 + 0.038 * sin(14 * a)
            boite(a - 0.039, b - 0.049, a + 0.039, b + 0.036, 11, clair)
            face([(a - 0.049, b + 0.036), (a + 0.043, b + 0.036), (a, b + 0.073)], 12, "ba3931")
            boite(a - 0.012, b - 0.031, a + 0.009, b + 0.011, 13, bois)
        for a, b, k in ((0.287, 0.531, 1.0), (0.779, 0.477, 0.63)):
            face(
                [(a - 0.078 * k, 0.327), (a + 0.078 * k, 0.327), (a + 0.053 * k, b), (a - 0.053 * k, b)],
                14,
                "fff5cf",
            )
            face([(a - 0.079 * k, b), (a + 0.079 * k, b), (a, b + 0.064 * k)], 15, "b6452a")
            m.disque(*p(a, b, 17), 0.019 * k * w, FILET, LAITON, 9, 0.0015)
            for i in range(4):
                t = i * pi * 0.5 + 0.608 * k

                def aile(u, v):
                    return (a + k * (u * cos(t) - v * sin(t)), b + k * w / h * (u * sin(t) + v * cos(t)))

                face([aile(0.013, 0), aile(0.172, 0), aile(0.172, 0.036), aile(0.039, 0.017)], 16, bois)
            boite(a - 0.011, b - 0.127 * k, a + 0.011, b - 0.081 * k, 15, bois)
    elif s == 1:
        for a, b, r in ((0.199, 0.586, 0.156), (0.62, 0.42, 0.252), (0.841, 0.674, 0.132)):
            for j in range(5):
                u = a - r * (0.33 + 0.67 * (1 - j / 5) ** 1.68)
                v = b - r * 0.811 * j / 5
                t = a - r * (0.33 + 0.67 * (1 - (j + 1) / 5) ** 1.68)
                f = b - r * 0.811 * (j + 1) / 5
                dx = (u - a) * -0.844 * (1 - j / 5)
                ex = (t - a) * -0.844 * (1 - (j + 1) / 5)
                face([(u, v), (t, f), (t + 2 * ex, f + 0.0001), (u + 2 * dx, v)], 11, bois)
            boite(a - r, b, a + r, b + 0.006, 12, disque)
            for j in range(6):
                t = a + r * (0.143 + 0.109 * j)
                boite(t, b + 0.003, t + r * 0.085, b + r * rng.uniform(0.078, 0.282), 13, bois)
            if r > 0.24:
                boite(a - 0.123, 0.192, a - 0.097, b, 14, disque)
                boite(a - 0.101, 0.192, a - 0.095, b, 15, reflet)
    else:
        for i in range(7):
            a = 0.38 - 0.179 + 0.062 * i
            b = 0.428 + 0.154 * (1 - abs(i - 3) / 3)
            boite(a - 0.031, 0.316, a + 0.031, b, 12, INDIGO)
            face([(a - 0.041, b), (a + 0.041, b), (a, b + 0.053)], 13, bois)
            for j in range(3):
                boite(a - 0.006, b - 0.035 - j * 0.033, a + 0.006, b - 0.02 - j * 0.033, 14, reflet)
    for j in (0, 1):
        for i in range(7):
            a = 0.037 + i * 0.049
            if j:
                a = 1 - a
            b = 0.18 + 0.127 * cos(0.38 * i) + rng.uniform(0.032, 0.128)
            boite(a - 0.006, 0, a + 0.006, b * 0.63, 19, bois)
            for k in range(4):
                e = min(a, 1 - a, 0.027 + 0.01 * k)
                face(
                    [
                        (a - e, b * (0.736 - 0.173 * k)),
                        (a + e, b * (0.736 - 0.173 * k)),
                        (a, b * (1 - 0.171 * k)),
                    ],
                    20 + k,
                    bois if i % 3 else feuille,
                )
    for i in range(12):
        a = i / 12
        face(
            [
                (a, 0),
                (a + 1 / 12, 0),
                (a + 1 / 12, 0.069 + 0.036 * sin((i + 1) * 1.555)),
                (a, 0.069 + 0.036 * sin(i * 1.555)),
            ],
            25,
            bois,
        )
    for i in range(18):
        a = rng.uniform(0.019, 0.982)
        b = rng.uniform(0.028, 0.091)
        m.disque(*p(a, b, 26), rng.uniform(0.003, 0.008) * w, "ebc76b" if i % 4 else "fcebbb", TOILE, 6, 0.0017)


def feston(m, x, y, z, w, h, ton=GARANCE, *, reprise=False):
    """Le pli accompagne la chaînette des deux attaches. Les deux brins bordent le même tissu."""
    n = m.echelle(49, 23, 9)

    def p(i, k):
        u = i / n
        fl = sin(pi * u)
        oscillation = sin(14.5 * pi * u + 0.824 * k)
        return (
            x + w * (u - 0.5),
            y - h * ((0.693 + 0.137 * k) * fl + 0.167 * k + 0.029 * fl * oscillation),
            z + h * (0.182 + 0.078 * oscillation) * fl + 0.013 * k,
        )

    for i in range(n):
        for j in range(2):
            a, b = j / 2, (j + 1) / 2
            m.face(
                [p(i, a), p(i, b), p(i + 1, b), p(i + 1, a)],
                melange(ton, 0.848 + 0.17 * sin(14.5 * pi * (i + 0.5) / n)),
                ÉTOFFE,
            )
    if m.lisible:
        for j in (0.095, 0.891):
            galon(m, [(u, v, t + 0.007) for u, v, t in (p(i, j) for i in range(n + 1))], 0.012 * w / 2.5)
    # Deux lés qui se rencontrent sur le même piton ne le fabriquent qu’une fois.
    for i in (1,) if reprise else (-1, 1):
        m.disque(x + i * w * 0.5, y, z + 0.016, 0.041 * w, FILET, LAITON, 14, 0.034)


def tenture(m, x, y, z, sens, h, w, c):
    """Pan de velours à embrasse, plissé du cintre au tombé de sol."""
    n, montants = m.echelle(37, 13, 6), m.echelle(19, 9, 5)

    def plaque(i, j):
        u, t = i / n, j / montants
        v = abs(t - 0.601)
        repli = 0.41 + 0.59 * (v / 0.601) ** 0.83
        a = 8 * pi * u + 0.619 * sin(pi * t)
        p = x + sens * w * ((u - 0.21) * repli + 0.12 * cos(t * tau))
        haut = y + h * (1 - t) - 0.021 * t**6 * (1 + sin(a))
        return p, haut, z + w * ((0.059 + 0.051 * repli) * sin(a) + 0.11 * sin(t * 5.87))

    for j in range(montants):
        for i in range(n):
            t = c if i > 0 else "ce9632"
            ton = melange(
                t, 0.798 + 0.243 * cos(tau * 4 * (i + 0.5) / n + 0.619 * sin(pi * (j + 0.5) / montants))
            )
            m.face([plaque(i, j), plaque(i + 1, j), plaque(i + 1, j + 1), plaque(i, j + 1)], ton, ÉTOFFE)
    if m.lisible:
        for k in (0.019, 0.947):
            galon(
                m,
                [(u, v, t + 0.005) for u, v, t in (plaque(k * n, j) for j in range(montants + 1))],
                0.011 * h / 2.0,
            )
        yy = y + 0.394 * h
        m.bloc((x, yy, z), (0.476 * w, 0.044 * h, 0.297 * w), FILET, LAITON)
        u = x - 0.176 * sens * w
        galon(m, [(u, yy, z + 0.043), (u - 0.046 * sens * w, yy - 0.104 * h, z + 0.092)], 0.009)
        m.fut(
            (u - 0.046 * sens * w, yy - 0.104 * h, z + 0.092),
            (u - 0.046 * sens * w, yy - 0.192 * h, z + 0.092),
            0.017 * h,
            0.036 * h,
            MIEL,
            LAITON,
            10,
        )


def prisme(m, k):
    """La distance du panneau à l'axe est le rayon inscrit du triangle équilatéral."""
    r = 0.693 if k == 0 else 0.719
    w = r * sqrt(3)
    for h, t, d, ton in (
        (0.086, 0.16, 0.71, CADRE),
        (0.196, 0.081, 0.724, MIEL),
        (0.259, 0.059, 0.634, CADRE),
        (3.109, 0.091, r, CADRE),
        (3.171, 0.051, r + 0.027, MIEL),
    ):
        m.couronne(0, h, 0, d, t, ton, BOIS if ton == CADRE else LAITON, 18)
    m.fut((0, 0.19, 0), (0, 3.54, 0), 0.067, 0.039, FILET, LAITON, 10)
    m.boule((0, 3.324, 0), (0.103, 0.14, 0.103), MIEL, LAITON, 10, 7)
    for i in range(3):
        with m.repere(a=tau * i / 3):
            m.bloc((0, 1.688, r * 0.5 - 0.027), (w - 0.06, 2.748, 0.061), CUIVRE_VIEUX, BOIS)
            fond(m, 0, 0.393, r * 0.5 + 0.008, w - 0.123, 2.566, i + k, m.pres)
            m.fut((w * 0.5, 0.239, r * 0.5), (w * 0.5, 3.11, r * 0.5), 0.035, 0.035, FILET, LAITON, 8)
            for s in (-1, 1):
                m.bloc((s * (w * 0.5 - 0.044), 1.681, r * 0.5 + 0.024), (0.036, 2.699, 0.046), MIEL, LAITON)
            for y in (0.373, 2.983):
                m.bloc((0, y, r * 0.5 + 0.022), (w, 0.041, 0.051), FILET, LAITON)
    if m.pres:
        for i in range(26):
            with m.repere(a=i * tau / 26):
                m.bloc((0, 0.181, 0.722), (0.062, 0.042, 0.063), FILET, LAITON)


def castelet(m):
    """Maquette de l'amphithéâtre ouverte du côté du public, ciel de nuit en coulisse."""
    for x in (-1.212, -0.411, 0.411, 1.212):
        for z in (-0.456, 0.456):
            m.fut((x, 0.028, z), (x, 0.713, z), 0.069, 0.091, CADRE, BOIS, 9)
            for y in (0.113, 0.587):
                m.couronne(x, y, z, 0.089, 0.047, MIEL, LAITON, 10)
    for y, h, w, d, c in (
        (0.19, 0.084, 2.701, 1.139, CADRE),
        (0.587, 0.162, 2.674, 1.12, INDIGO),
        (0.683, 0.047, 2.781, 1.19, MIEL),
        (0.734, 0.064, 2.799, 1.199, CADRE),
    ):
        m.bloc((0, y, 0), (w, h, d), c, BOIS)
    m.bloc((0, 1.286, -0.451), (2.608, 1.412, 0.081), CADRE, BOIS)
    fond(m, 0, 0.788, -0.406, 2.509, 1.173, 2, m.pres)
    # Quatorze assises vues du mur de scène et quatorze colonnes au fond du modèle.
    for j in range(14):
        a, b = 0.371 + 0.041 * j, 0.411 + 0.041 * j
        y = 0.839 + 0.018 * j
        n = m.echelle(31, 13, 10)

        def p(i, r, v):
            angle = (i / n - 0.5) * pi
            return r * sin(angle), v, 0.53 - r * 0.81 * cos(angle)

        for i in range(n):
            m.face([p(i, a, y), p(i, b, y), p(i + 1, b, y), p(i + 1, a, y)], "e6c982", BOIS)
            m.face([p(i, a, y - 0.019), p(i, a, y), p(i + 1, a, y), p(i + 1, a, y - 0.019)], "a0764c", BOIS)
    m.bloc((0, 0.799, 0.507), (1.323, 0.083, 0.176), "bf773c", BOIS)
    for i in range(14):
        a = (i / 13 - 0.5) * 2.437
        x, z = 0.995 * sin(a), 0.53 - 0.809 * cos(a)
        m.fut((x, 1.048, z), (x, 1.3, z), 0.019, 0.015, "f5dea5", GRAVURE, 9)
        m.bloc((x, 1.306, z), (0.057, 0.023, 0.057), "ffe9c3", GRAVURE)
    for s in (-1, 1):
        m.bloc((s * 1.25, 1.389, 0), (0.11, 1.24, 1.053), CADRE, BOIS)
        for x in (1.123, 1.293):
            m.fut((x * s, 0.754, 0.508), (x * s, 1.952, 0.508), 0.053, 0.045, "f7d09f", GRAVURE, 10)
            for y in (0.832, 1.87):
                m.couronne(x * s, y, 0.508, 0.079, 0.062, MIEL, LAITON, 10)
        tenture(m, 0.981 * s, 0.789, 0.463, s, 1.148, 0.376, GARANCE)
    m.bloc((0, 1.974, 0.021), (2.787, 0.108, 1.142), INDIGO, BOIS)
    for y in (1.914, 2.048):
        m.bloc((0, y, 0.532), (2.886, 0.048, 0.155), FILET, LAITON)
    for i in (-1, 1):
        feston(m, i * 0.523, 1.936, 0.589, 1.062, 0.282)
    astre(m, 0, 2.023, 0.693, 0.266, 16)
    for i in range(-4, 5):
        m.disque(i * 0.273, 0.604, 0.573, 0.033, FILET, LAITON, 10, 0.018)


def pigments(m):
    """Le dernier bleu est encore ouvert. Le rouleau d'essai et les brosses sont à portée."""
    m.bloc((0, 0.149, 0), (2.308, 0.159, 0.759), CADRE, BOIS)
    m.bloc((0, 0.536, 0), (2.272, 0.697, 0.714), "9e4b2e", BOIS)
    m.bloc((0, 0.932, 0), (2.384, 0.121, 0.828), CADRE, BOIS)
    if not m.pres:
        return
    for i in range(-2, 3):
        for j in range(3):
            u, v = i * 0.443, 0.329 + j * 0.217
            m.bloc((u, v, 0.364), (0.426, 0.197, 0.061), "b86b3d", BOIS)
            m.disque(u, v, 0.406, 0.036, MIEL, LAITON, 10, 0.041)
    for i, c in enumerate(("a64233", "d6922b", "f7eac5", "4e8d76", "427695", "3969a5")):
        x = -0.879 + 0.313 * i
        z = -0.126 + 0.081 * sin(i * 1.371)
        m.fut((x, 0.989, z), (x, 1.126, z), 0.094, 0.12, c, GRAVURE, 16)
        m.couronne(x, 1.119, z, 0.126, 0.024, FILET, LAITON, 16)
        m.couronne(x, 1.131, z, 0.107, 0.005, c, TOILE, 16)
        if i < 5:
            m.couronne(x, 1.143, z, 0.123, 0.035, CADRE, BOIS, 16)
    m.couronne(0.969, 1.128, -0.07, 0.121, 0.279, "bf763c", CUIVRE, 14)
    for i in range(7):
        a = i * 2.293
        u, v = 0.966 + 0.158 * cos(a), -0.074 + 0.146 * sin(a)
        h = 1.48 + 0.094 * sin(i * 1.641)
        m.fut((0.968, 1.106, -0.073), (u, h, v), 0.009, 0.013, "eac693", BOIS, 7)
        m.fut(
            (u, h, v),
            (u + 0.029 * cos(a), h + 0.086, v + 0.027 * sin(a)),
            0.028,
            0.009,
            INDIGO if i % 2 else CADRE,
            TOILE,
            9,
        )
    m.bloc((-0.178, 1.002, 0.237), (1.603, 0.018, 0.232), "fceacd", TOILE)
    for i, c in enumerate(("c35043", "ffc96b", "65a475", "58a5b4", "264069")):
        m.bloc((-0.764 + i * 0.269, 1.015, 0.247), (0.203, 0.01, 0.093 + 0.048 * cos(i)), c, TOILE)
    m.fut((0.651, 1.051, 0.118), (0.651, 1.051, 0.368), 0.054, 0.054, "ecddc2", TOILE, 16)


def rouleaux(m):
    """Casier à maquettes et bobines de toile."""
    for x in (-0.579, 0.579):
        m.bloc((x, 0.41, 0), (0.07, 0.761, 0.71), CADRE, BOIS)
    for j in range(3):
        y = 0.139 + 0.289 * j
        m.bloc((0, y, 0), (1.128, 0.058, 0.727), "9f6237", BOIS)
        for i in range(5):
            x = (i - 2) * 0.212
            m.fut(
                (x, y + 0.129, -0.336),
                (x, y + 0.129, 0.49 + 0.046 * sin(i + 6 * j)),
                0.097,
                0.097,
                ("f9d793", "7a2c39", "345266")[(i + j) % 3],
                ÉTOFFE,
                12,
            )
            if m.pres:
                m.fut(
                    (x, y + 0.129, 0.422),
                    (x, y + 0.129, 0.61 + 0.046 * sin(i + 6 * j)),
                    0.033,
                    0.035,
                    CADRE,
                    BOIS,
                    10,
                )
                m.disque(x, y + 0.129, 0.357, 0.101, FILET, LAITON, 12, 0.024)
