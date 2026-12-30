"""Tilleul du bourg. Le tronc, les racines, les charpentières et les ramilles
rejoignent le même pied à chaque niveau de détail, y compris depuis les moulins.
"""

from math import cos, sin, tau
from random import Random
from maillage import V, TRONC, PATE, melange

VERT = "73683b"
FENDU = "533e2a"
MOUSSE = "63703b"


def nervures(m, axe, largeurs, g):
    """Canaux irréguliers qui tournent autour des contreforts du tronc."""
    for j in range(m.echelle(28, 16, 6)):
        a = j * 2.399
        debut = 0 if j % 3 else 2
        n = len(axe) - 1 - (j % 4)
        l = g.uniform(0.026, 0.093)
        bande = []
        r = []
        for i in range(debut, n):
            x, y, z = axe[i]
            angle = a + 0.249 * sin(0.784 * i + j) + 0.194 * i
            large = largeurs[i] * (0.953 + 0.037 * sin(i * 1.468 + j))
            bande.append(V((x + large * cos(angle), y, z + large * sin(angle))))
            r.append(l * (0.539 + 0.678 * cos((i + 0.227 * j) * 0.83) ** 2) if i + 1 < n else 0.006)
        m.courbe(bande, r, (VERT, FENDU, MOUSSE, "88784e")[j % 4], TRONC, m.echelle(7, 5, 4), lisser=True)


def fourches(m):
    """Le pli de l'écorce passe devant la fourche à mi-hauteur, à l'aplomb du banc."""
    g = Random(423651)
    points = [
        (-0.182, -0.341, -0.032),
        (-0.142, 0.155, 0.018),
        (-0.137, 0.462, 0.019),
        (-0.217, 0.926, 0.051),
        (-0.172, 1.479, 0.074),
        (-0.021, 2.073, 0.108),
        (0.367, 2.685, 0.159),
        (0.729, 3.187, 0.187),
        (0.892, 3.718, 0.208),
        (0.935, 4.213, 0.068),
        (0.912, 4.786, -0.126),
        (0.941, 5.494, -0.115),
        (0.972, 6.576, -0.227),
        (0.788, 8.126, -0.281),
        (0.665, 9.432, -0.324),
        (0.517, 11.553, -0.396),
    ]
    r = [
        0.87,
        0.716,
        0.628,
        0.512,
        0.438,
        0.392,
        0.37,
        0.474,
        0.421,
        0.376,
        0.377,
        0.362,
        0.324,
        0.212,
        0.118,
        0.024,
    ]
    m.courbe(points, r, VERT, TRONC, m.echelle(28, 17, 10), lisser=True)
    nervures(m, points, r, g)
    # Les racines disparaissent dans le terrain avant les massifs et l'allée.
    for i in range(12):
        a = i * tau / 12 + g.uniform(-0.207, 0.207)
        c, s = cos(a), sin(a)
        u = V((c, 0, s))
        v = V((-s, 0, c))
        o = V((-0.147, 0.019, 0.012))
        fin = g.uniform(1.448, 2.471)
        courbe = []
        for dist, y, d in (
            (0.236, 1.117, 0.092),
            (0.429, 0.62, 0.126),
            (0.682, 0.24, 0.051),
            (0.945, 0.144, -0.128),
            (0.87 * fin, 0.078, 0.115),
            (fin, -0.024, 0.131),
        ):
            courbe.append(o + dist * u + v * d * sin(float(i)) + V((0, y, 0)))
        m.courbe(
            courbe,
            [0.124, 0.193, 0.206, 0.139, 0.058, 0.013],
            MOUSSE if i % 3 == 0 else VERT,
            TRONC,
            m.echelle(10, 7, 5),
            lisser=True,
        )
        if m.pres:
            m.courbe(
                [courbe[3], courbe[4] - 0.327 * v, courbe[5] - 0.611 * v],
                [0.086, 0.066, 0.01],
                FENDU,
                TRONC,
                6,
                lisser=True,
            )
    # Quatre lignes principales, chacune comporte un coude différent.
    axes = [
        [
            (0.0, 2.142, 0.156),
            (0.627, 2.773, 0.41),
            (1.055, 3.725, 0.503),
            (1.385, 4.166, 0.44),
            (1.526, 5.637, 0.313),
            (1.68, 6.399, 0.267),
            (2.236, 8.371, 0.197),
            (3.554, 9.414, -0.182),
        ],
        [
            (0.073, 2.524, 0.176),
            (-0.071, 3.373, 0.261),
            (-0.311, 4.335, 0.378),
            (-0.548, 5.286, 0.461),
            (-0.57, 5.724, 0.477),
            (-0.775, 6.523, 0.614),
            (-1.473, 7.916, 0.752),
            (-3.602, 8.633, 0.556),
        ],
        [
            (0.872, 3.638, 0.201),
            (0.973, 4.314, -0.543),
            (1.086, 5.506, -1.463),
            (0.961, 6.477, -1.87),
            (1.428, 6.965, -2.681),
            (2.147, 7.208, -3.942),
            (2.137, 8.736, -4.973),
            (1.965, 9.461, -5.631),
        ],
        [
            (0.876, 3.749, 0.226),
            (0.346, 4.373, 0.581),
            (0.29, 5.246, 0.875),
            (0.539, 6.283, 1.289),
            (0.242, 7.125, 1.879),
            (0.06, 7.892, 2.664),
            (-0.391, 8.773, 3.093),
            (-0.885, 9.477, 3.841),
        ],
    ]
    for i, axe in enumerate(axes):
        m.courbe(
            axe,
            [0.244, 0.169, 0.153, 0.127, 0.109, 0.081, 0.055, 0.013]
            if i != 1
            else [0.088, 0.071, 0.061, 0.059, 0.054, 0.04, 0.031, 0.011],
            (VERT, FENDU, "685035", MOUSSE)[i],
            TRONC,
            m.echelle(13, 9, 6),
            lisser=True,
        )
    return [[V(p) for p in a] for a in axes]


def ramure(m, cime):
    g = Random(88174)
    with m.repere(193.2, 0, -3074.65):
        axes = fourches(m)
        rameaux = []
        for i in range(17):
            a = tau * (i + 0.083 * sin(i * 1.7)) / 17
            c, s = cos(a), sin(a)
            r = 4.332 + 1.636 * abs(c) + 0.92 * sin(7.0 * a)
            y = 7.486 + 0.692 * sin(3.0 * a + 0.5) + 0.98 * abs(c) + 1.613 * max(0.0, s) - 0.466 * max(0.0, -c)
            if c < -0.42:
                y += (-c - 0.42) * 2.45
                r *= 1.0 - 0.286 * (-c - 0.42)
            w = 1.862 + 0.447 * sin(i * 4.3)
            bout = V((r * c + 0.398, y - 0.095, r * s))
            proches = [point for axe in axes for point in axe[2:6]]
            depart = min(proches, key=lambda p: (p - bout).length)
            normal = V((-s, 0, c))
            creux = V((0, -0.463 - 0.65 * g.random(), 0))
            milieu = depart.lerp(bout, 0.578) + creux + normal * g.uniform(-0.486, 0.486)
            branche = [
                depart,
                depart.lerp(milieu, 0.39) + V((0, 0.121, 0)),
                milieu,
                milieu.lerp(bout, 0.461) - 0.18 * normal,
                bout,
            ]
            m.courbe(
                branche,
                [0.149, 0.141, 0.129, 0.077, 0.025],
                VERT if i % 3 else FENDU,
                TRONC,
                m.echelle(8, 7, 5),
                lisser=True,
            )
            rameaux.extend(branche[2:])
            for k in (-1, 1):
                u = milieu.lerp(bout, 0.636) + normal * (0.586 * k)
                q = u + normal * (0.447 * k) + V((0, 0.431, 0.027))
                m.courbe([milieu, u, q], [0.058, 0.026, 0.004], "83764a", TRONC, m.echelle(6, 5, 4), lisser=True)
                rameaux.append(q)
            ton = ("54833c", "476b35", "8fab43", "4f832e")[i % 4]
            cime(m, g, bout, (w, 1.672 + 0.3 * c, w * 0.815), ton, 619)
        for i in range(36):
            a = tau * (i + 0.38) / 36
            c, s = cos(a), sin(a)
            r = 5.193 + 1.928 * abs(c) + 0.843 * sin(5 * a)
            y = 6.564 + 0.814 * sin(a * 4.674) + 0.383 * c + 0.489 * cos(a * 3.072) + 3.316 * max(0.0, s)
            w = g.uniform(0.573, 1.171)
            if c < -0.24:
                r *= 1.0 - 0.22 * (-c - 0.24)
                y += 1.48 * (-c - 0.24)
            if s > 0.06:
                y += 0.56 * max(0.0, -0.91 * c)
            elif c < -0.19:
                r += 0.583
                y += 0.483
            if c > 0.481 and c < 0.86 and s < -0.063:
                y -= 0.19
            if c > 0.861:
                y += 1.266 * c
                r -= 0.339 * c
            if c < -0.301 and s > 0.03:
                y -= 1.016
            if c < -0.771 and s < -0.063:
                y -= 0.581
            bout = V((r * c + 0.589, y, r * s))
            bas = min(rameaux, key=lambda p: (p - bout).length)
            milieu = bas.lerp(bout, 0.5) + V((-0.115, -0.208, 0.144))
            m.courbe([bas, milieu, bout], [0.076, 0.054, 0.019], VERT, TRONC, m.echelle(7, 5, 4), lisser=True)
            cime(m, g, bout, (w, 0.946, w * 0.832), ("7cab45", "689c34", "51894a", "abc659")[i % 4], 242)
        # Cœur et faîte très irréguliers. Conserver une trouée au-dessus de la fourche.
        for i in range(12):
            a = tau * i / 12
            r = 3.639 + 0.723 * sin(a * 3.6)
            h = 10.423 + sin(i * 4.0) * 0.637
            cime(
                m,
                g,
                (0.334 + r * cos(a), h, r * sin(a)),
                (2.813, 2.152, 2.522),
                "87a84a" if i % 3 else "678639",
                412,
            )
        cime(m, g, (0.29, 11.28, 0.116), (4.311, 2.263, 4.436), "86a748", 1419)


def pepites(m):
    """Fétuques par petites nappes sur les mêmes rives que le semis du plateau."""
    if not m.lisible:
        return
    import numpy as np
    from gazon_tilleul import lits

    g = Random(62593)
    n = m.echelle(3694, 932, 0)
    x = np.array([g.uniform(174.0, 212.0) for _ in range(n)])
    z = np.array([g.uniform(-3081.0, -3061.6) for _ in range(n)])
    y = lits(x, z)
    couleur = ("7fac36", "9ebc52", "77a148", "afd659", "638338")
    for x0, y0, z0 in zip(x, y, z):
        if not y0 or y0 > 0.139:
            continue
        h = g.uniform(0.114, 0.242) * (0.857 + 0.148 * sin(x0 * 1.536) + 0.257 * cos(z0 * 3.054))
        c = g.choice(couleur)
        for i in range(8):
            a = 2.401 * i + 0.927 * sin(3.0 * x0)
            s, b = sin(a), cos(a)
            u, v = x0 + s * g.uniform(0.021, 0.158), z0 + b * g.uniform(0.021, 0.127)
            lat = g.uniform(0.016, 0.039)
            dx, dz = lat * b, -s * lat
            pousse = (u + 0.618 * h * s, y0 + h * g.uniform(0.687, 1.336), v + 0.437 * h * b)
            m.face(
                [(u - dx, y0 - 0.013, v - dz), pousse, (u + dx, y0 - 0.013, v + dz)],
                c,
                PATE,
                tons=(melange(c, 0.511), melange(c, 1.308), melange(c, 0.847)),
            )
