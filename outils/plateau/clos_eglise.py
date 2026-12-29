"""Plantations du premier plan de l'église et volumes de sa rue arrière.

La ramure reste géométrique autour du marcheur. Le nombre de nœuds de
l'enveloppe et le détail des folioles diminuent séparément en s'éloignant.
"""

from math import sin, cos, pi, tau, sqrt
from random import Random

from mathutils import Vector as V
from maillage import BLOC, BOIS, TRONC, PLEIN, GRÈS, CHAUX, ÉMAIL, LIMBE, TUILE, MOUSSE, PETALE, melange
from arbre_du_puits import feuille
from remplage import PALE
from eglise_plan import ARBRES, CYPRES, BORDURES, MEULIERES, FOURRES


def ombrelles(m, i, h, r):
    g = Random(i + 774)
    rayon = h * 0.026
    a = g.uniform(-0.347, 0.347)
    b = g.uniform(-0.491, 0.491)
    tronc = [
        (0, -0.343, 0),
        (0, 0.291, 0),
        (a * 0.453, h * 0.249, b * 0.234),
        (a, h * 0.477, b),
        (a * 0.659, h * 0.708, b * 1.25),
    ]
    m.courbe(
        tronc,
        [rayon * 1.66, rayon * 1.12, rayon, rayon * 0.783, rayon * 0.147],
        "534635",
        TRONC,
        n=m.echelle(11, 7, 5),
        lisser=True,
    )
    if m.pres:
        for j in range(7):
            v = j * tau / 7
            t = g.uniform(1.11, 1.9)
            x, z = cos(v) * t * rayon, sin(v) * t * rayon
            m.fut((0, 0.617, 0), (x, -0.159, z), rayon * 0.679, rayon * 0.155, "493e2c", TRONC, 7)
    if not m.lisible:
        m.boule((a, h * 0.716, b), (r, h * 0.301, r * 0.891), "47703b", LIMBE, 8, 6)
        return
    clairs = ("90ad39", "8daa3c", "638d37", "5b8b31", "799c35", "789743")
    for j in range(15):
        v = j * 2.399963 + g.random() * 0.4
        t = (j + 0.51) / 15
        d = r * (0.677 if t < 0.725 else 0.081 + 1.79 * (1.0 - t))
        p = V((a + d * cos(v), h * ((0.712 + t * 0.242) if i == 9 else (0.427 + t * 0.503)), b + d * sin(v)))
        pied = V((a, h * (0.252 + 0.351 * t), b))
        brin = V((a + d * 0.34 * cos(v + 0.162), h * (0.435 + t * 0.39), b + d * 0.315 * sin(v + 0.162)))
        m.courbe(
            [pied, brin, p],
            [rayon * 0.393, rayon * 0.239, rayon * 0.056],
            "4e4b26",
            TRONC,
            n=m.echelle(7, 5, 4),
            lisser=True,
        )
        rr = r * (0.526 if t < 0.75 else 0.465)
        ton = melange(g.choice(clairs), 0.778 + 0.439 * t)
        m.boule(p, (rr, rr * 0.763, rr * 0.894), melange(ton, 0.667), PLEIN, 7, 5)
        for k in range((4 if i < 9 else 5) if m.pres else 2):
            u = tau * k / 5 + j * 3.59
            w = p + V((0.629 * rr * cos(u), rr * g.uniform(-0.32, 0.497), 0.624 * rr * sin(u)))
            col = melange(ton, g.uniform(0.779, 1.139))
            m.boule(w, (rr * 0.457, rr * 0.343, 0.428 * rr), col, PLEIN, m.echelle(5, 5, 4), m.echelle(4, 3, 3))
            if not m.pres:
                continue
            f = Random(82681 + i * 73 + j * 41 + k)
            for _ in range(88 if i in (9, 10, 11, 12) else 38):
                a0 = f.uniform(0, tau)
                y = f.uniform(-0.956, 0.968)
                co = sqrt(1.0 - y * y)
                o = w + V((0.5 * rr * co * cos(a0), 0.43 * rr * y, 0.498 * rr * co * sin(a0)))
                feuille(
                    m,
                    o,
                    a0 + f.uniform(-0.951, 0.931),
                    rr * f.uniform(0.102, 0.204),
                    f,
                    melange(col, 0.939 + 0.29 * y),
                )


def cypres(m, i, h):
    g = Random(513 + i)
    m.fut((0, -0.289, 0), (0.03, h * 0.893, 0.046), 0.091, 0.027, "51442d", TRONC, 7)
    n = m.echelle(18, 11, 7)
    ton = g.choice(("4f7432", "4f722d", "577437", "4e7826"))

    def forme(t):
        return (
            h
            * (0.033 + 0.061 * sqrt(max(0.001, 1.0 - ((t - 0.411) / 0.61) ** 2)))
            * (1.0 - max(0.0, t - 0.35) ** 1.541 * 1.728)
        )

    profil = [(0.096, 0.059)] + [(h * (0.044 + 0.933 * k / n), max(0.01, forme(k / n))) for k in range(1, n + 1)]
    for (a, r), (b, q) in zip(profil, profil[1:]):
        m.fut(
            (0.011 * a, a, 0),
            (0.011 * b, b, 0),
            r,
            q,
            melange(ton, 0.635 + 0.083 * a),
            LIMBE,
            m.echelle(12, 9, 7),
            cap=False,
            nuance=0.17,
        )
    if not m.lisible:
        return
    for j in range(m.echelle(137, 53, 0)):
        v = 2.388 * j
        t = g.uniform(0.068, 0.956)
        r = forme(t)
        x, z = r * 0.72 * cos(v), r * 0.754 * sin(v)
        k = r * g.uniform(0.259, 0.469)
        p = V((x, h * t, z))
        couleur = melange(ton, g.uniform(0.833, 1.197))
        m.boule(p, (k, k * 1.646, k), couleur, LIMBE, 5, 3)
        if m.pres:
            f = Random(2873 * i + j + 88)
            for brin in range(4):
                t = f.uniform(0.68, 1.682) * k
                axe = v + 0.365 * (brin - 1.5)
                q = p + V((cos(axe) * t, (1.01 + 0.134 * brin) * k, sin(axe) * t))
                u = V((-sin(axe) * k * 0.393, 0, cos(axe) * k * 0.393))
                m.face([p - u, p + u, q], couleur, LIMBE)


def allée(m):
    """Les buis suivent l'allée, avec des interruptions pour les deux chemins."""
    for s in (-1, 1):
        for j, (z, t) in enumerate(BORDURES):
            g = Random(303 + j * 91 - s)
            with m.repere(s * 3.777, -z * 0.001312, z):
                m.bloc((0, 0.169, 0), (0.524, 0.486, t), "658432", LIMBE)
                if m.lisible:
                    for k in range(round(t / 0.252)):
                        a = -0.5 * t + 0.126 + 0.252 * k
                        b = g.uniform(0.24, 0.369)
                        c = g.choice(("739730", "689027", "7f9d33", "639732"))
                        m.boule((0, 0.29, a), (0.364, b, 0.351), c, LIMBE, 6, 4)
                        if m.pres:
                            f = Random(40847 + k * 41 + j)
                            for _ in range(67):
                                x = f.uniform(-0.329, 0.327)
                                p = V((x, b + 0.239 - 0.764 * x * x, a + f.uniform(-0.266, 0.26)))
                                feuille(
                                    m,
                                    p,
                                    f.uniform(0, tau),
                                    f.uniform(0.054, 0.153),
                                    f,
                                    melange(c, f.uniform(0.897, 1.37)),
                                )
    for s in (-1, 1):
        # La pelouse se raccorde au terrain existant sous les arbres.
        for j in range(13):
            z = 24.475 + 2.36 * j
            if j == 0:
                continue
            a = 4.091 if z < 54.9 else 7.735
            b = 21.971

            def point(x, t):
                return (s * x, 0.041 - 0.00125 * t, t)

            m.face([point(a, z), point(a, z + 2.36), point(b, z + 2.36), point(b, z)][::s], "91b633", MOUSSE)
        if not m.pres:
            continue
        g = Random(83911 + s)
        # Petits massifs de buis bas. Le croisement de la voirie
        # garde une lacune nette entre les banquettes et les brins.
        for j in range(1480):
            x = s * g.uniform(3.616, 10.623)
            z = g.uniform(58.1, 65.417)
            if z < 61.0 + 0.14 * (abs(x) - 5.551):
                continue
            if s == -1 and z < 63.8 and abs(x) > 5.092:
                continue
            if s == 1 and abs(x) > 7.654 and z < 62.42:
                continue
            if abs(x) > 6.4 and g.random() < 0.473:
                continue
            p = V((x, -0.00126 * z + 0.035, z))
            w = g.uniform(0.059, 0.174)
            hauteur = 0.076 + 0.137 * min(1.0, (abs(x) - 3.661) * 1.416)
            q = p + V((g.uniform(-0.041, 0.051), hauteur, 0.015))
            col = g.choice(("749634", "90ae3c", "839632", "86a333", "8c9f49"))
            m.face([p + V((-w, 0, 0)), p + V((w, 0, 0)), q], col, LIMBE)
            for k in range(3):
                feuille(m, q, g.random() * tau, g.uniform(0.062, 0.177), g, melange(col, g.uniform(0.94, 1.18)))
        for j in range(671):
            x = s * g.uniform(5.6, 20.515)
            z = g.uniform(28.0, 53.806)
            for k in range(g.randrange(3, 8)):
                a = g.uniform(0, tau)
                col = g.choice(("88a137", "98b83b", "b4cd6d", "5e9638", "c3cc69"))
                if k == 1 and j % 17 == 0:
                    col = "f1dd8d"
                c = V((x + 0.139 * cos(a), 0.037 - 0.00125 * z, z + 0.139 * sin(a)))
                d = V((0.029 * cos(a), 0, 0.029 * sin(a)))
                m.face(
                    [
                        c - d,
                        c + d,
                        c + V((g.uniform(-0.057, 0.05), g.uniform(0.093, 0.236), g.uniform(-0.073, 0.092))),
                    ],
                    col,
                    PETALE,
                )


def maison(m, w, d, h, ouest):
    """Les volumes crème que l'on aperçoit au-dessus des arbres sont de vrais toits."""
    ton = "f0e2c7" if ouest else "e5d7bf"
    m.bloc((0, h * 0.5 - 0.412, 0), (w, h + 0.824, d), ton, CHAUX)
    m.toit(w + 1.079, d + 0.981, h, d * 0.384, "rouge", 0.0, False)
    for s in (-1, 1):
        with m.repere(0, 0, s * d * 0.5, pi if s < 0 else 0):
            for y in (1.245, 4.349, 8.376, 12.175, h - 0.368):
                m.bloc((0, y, 0.034), (w + 0.087, 0.196, 0.231), "b2a183", BLOC)
            if not m.lisible:
                continue
            for i in range(-2, 3):
                for k in range(4):
                    if i == k == 0:
                        m.bloc((0, 1.424, 0.063), (2.191, 3.124, 0.164), "513929", BOIS)
                        for cote in (-1, 1):
                            m.bloc((cote * 1.173, 1.471, 0.139), (0.217, 3.218, 0.391), PALE, GRÈS)
                            m.bloc((cote * 0.517, 1.37, 0.154), (0.977, 2.567, 0.07), "7c5035", BOIS)
                            m.disque(0.136 * cote, 1.17, 0.229, 0.061, "ce9f45", GRÈS, 7, 0.096)
                        m.bloc((0, 3.12, 0.166), (2.785, 0.237, 0.52), PALE, GRÈS)
                        continue
                    x = i * w * 0.187
                    y = h * (0.166 + 0.224 * k)
                    for a in (-1, 1):
                        m.bloc((x + a * 0.354, y, 0.043), (0.667, 1.687, 0.104), "474843", ÉMAIL)
                        m.bloc((x + a * 0.774, y, 0.049), (0.108, 1.932, 0.218), PALE, GRÈS)
                        m.bloc((x, y + 0.938 * a, 0.084), (1.777, 0.117, 0.378), PALE, GRÈS)
                    m.bloc((x, y, 0.089), (1.472, 0.051, 0.081), "69472a", BOIS)
        with m.repere(s * w * 0.5, 0, 0, -s * pi * 0.5):
            m.face([(-d * 0.5, h, 0.069), (d * 0.5, h, 0.069), (0, h + d * 0.384, 0.069)], ton, CHAUX)
            if not m.lisible:
                continue
            for j in (-1, 0, 1):
                for y in (3.446, 7.435, 11.447, 14.126):
                    x = j * d * 0.289
                    m.bloc((x, y, 0.043), (1.336, 1.84, 0.132), "50483b", ÉMAIL)
                    m.bloc((x, y - 0.976, 0.094), (1.659, 0.152, 0.376), PALE, GRÈS)
    if ouest:
        x = -w * 0.117
        m.bloc((x, h + 5.579, -3.15), (5.663, 12.027, 6.037), ton, CHAUX)
        for k in (-1, 1):
            m.bloc((x + k * 1.41, h + 8.851, -0.102), (0.623, 1.957, 0.079), "423931", ÉMAIL)
        m.fut((x, h + 11.583, -3.15), (x, h + 14.898, -3.15), 4.648, 0.046, "ab6749", TUILE, 4, angle=pi / 4)
    for k in (-1, 0, 1):
        m.bloc((0.268 * w * k, h + d * 0.236, 0.133 * d), (1.074, d * 0.221, 0.921), "baa684", BLOC)


def arbres(m):
    for i, (x, z, w, d, h) in enumerate(MEULIERES):
        with m.repere(x, -0.041, z):
            maison(m, w, d, h, i == 0)
    for i, (x, z, h) in enumerate(CYPRES):
        with m.repere(x, -0.00127 * z, z):
            cypres(m, i, h)
    for i, (x, z, h, r) in enumerate(ARBRES):
        with m.repere(x, -0.00127 * z, z):
            ombrelles(m, i, h, r)
    for i, (x, z, h, r) in enumerate(FOURRES):
        with m.repere(x, -0.00127 * z, z):
            g = Random(2381 + i)
            for k in range(m.echelle(24, 12, 4)):
                t = k / 24
                a = k * 2.3961
                c = V((0.716 * r * (1.0 - t) * cos(a), h * (0.21 + 0.484 * t), 0.652 * r * (1.0 - t) * sin(a)))
                teinte = g.choice(("3c6229", "50792e", "5c831e", "375e24"))
                m.boule(
                    c, (r * 0.518, h * 0.38, r * 0.564), teinte, PLEIN, m.echelle(7, 5, 4), m.echelle(5, 4, 3)
                )
                if not m.pres:
                    continue
                for _ in range(22):
                    v = a + g.uniform(-1.85, 1.85)
                    y = g.uniform(-0.041, 0.344)
                    o = c + V((r * 0.471 * cos(v), h * y, r * 0.443 * sin(v)))
                    feuille(m, o, v, g.uniform(0.146, 0.285), g, melange(teinte, 1.0 + y * 0.7))
    allée(m)
