"""Assises du vallon et nez du guet. Altitudes dans le repère du 002."""

from math import cos, sin, tau, hypot
from random import Random

from maillage import X, Y, Z, ROC, MOUSSE, LIMBE, melange, rotation
from urbus_flore import feuille


def _joint(o, p, a, r, rayon=0.28):
    """Petit éventail de graminées et de saxifrages dans un lit de grès."""
    for k in range(13):
        b = a + k * 2.4
        n = cos(b) * X + sin(b) * Z
        u = n.cross(Y)
        pied = p + n * rayon * r.uniform(0.0, 0.55) - Y * 0.037
        h = rayon * r.uniform(0.49, 1.74)
        feuille(
            o,
            pied,
            pied + n * rayon * 0.87 + Y * h,
            u * h * 0.074,
            r.choice(["968441", "777a28", "af9e48", "748837"]),
            LIMBE,
        )


def _face(g, o, points, ton, mat=ROC):
    o.face(points, ton, mat)
    g.appuis.face(points)


def _guet(g):
    # La lèvre est dessinée depuis le fond du vallon. Les joints changent
    # de profondeur d'un lit à l'autre sans déplacer le point du texte.
    r = Random(23166)
    o = g.lot("GresSavane_Guet", "Ouest")
    coupes = [
        (-12, -5.21, 5.3),
        (-10.75, -1.32, 5.92),
        (-9.1, -0.54, 6.37),
        (-7.92, -0.97, 6.59),
        (-7.32, -0.06, 7.59),
        (-6.14, 0.47, 7.95),
        (-4.65, 0.48, 8.016),
        (-4.24, 0.16, 8.031),
        (-4.05, 0.55, 8.047),
        (-2.47, 0.72, 8.068),
        (-0.92, 0.89, 8.031),
        (0.28, 0.81, 8.042),
        (0.62, 0.487, 8.071),
        (1.51, 0.739, 8.068),
        (2.79, 0.501, 8.05),
        (3.29, -0.16, 8.04),
        (3.94, 0.59, 8.024),
        (6.14, 0.24, 8.001),
        (7.5, 0.57, 7.91),
        (9.0, 0.323, 7.12),
        (11.4, -0.94, 5.32),
        (12.0, -5.0, 5.17),
    ]
    couches = [
        (-0.2, 0.61, "74402b"),
        (0.13, 0.372, "9f5b39"),
        (0.193, 0.341, "ba7643"),
        (0.204, 0.184, "744332"),
        (0.292, 0.078, "995032"),
        (0.361, 0.154, "b65b3b"),
        (0.38, 0.19, "db9950"),
        (0.487, 0.02, "85412e"),
        (0.539, -0.052, "874a33"),
        (0.548, -0.251, "622d24"),
        (0.581, -0.163, "6b3726"),
        (0.597, 0.128, "a45139"),
        (0.713, 0.054, "bf6743"),
        (0.751, -0.239, "7a4538"),
        (0.852, -0.171, "894634"),
        (0.876, -0.124, "9c5133"),
        (0.908, 0.197, "a7562e"),
        (0.978, 0.224, "dd995e"),
        (1.0, 0.139, "dfb179"),
    ]
    courbe = None
    for k, (fraction, saillie, ton) in enumerate(couches):
        contour = []
        for i, (dx, cap, sommet) in enumerate(coupes):
            t = 1 - fraction
            cote = (
                3
                + fraction * (sommet - 3)
                + t * (0.16 * cos(dx * 0.74) + r.uniform(-0.019, 0.019))
            )
            p = X * (-1640 + dx + 0.29 * t * sin(0.73 * dx)) + Y * cote
            p += Z * (
                743.61
                + cap
                + saillie
                + 0.14 * sin(i * 1.98 + k * 0.214)
                + r.uniform(-0.023, 0.024)
            )
            contour.append(p)
            if courbe and i:
                _face(
                    g,
                    o,
                    [courbe[i - 1], courbe[i], p, contour[-2]],
                    melange(ton, 0.935 + 0.079 * sin(2.1 * i) + 0.091 * r.random()),
                )
                if k in (3, 7, 13, 16) and r.random() < 0.54:
                    q = courbe[i - 1].lerp(courbe[i], r.uniform(0.17, 0.79))
                    _joint(o, q + Z * 0.012, i, r, r.uniform(0.096, 0.31))
        courbe = contour
    fond = [X * (-1640 + dx) + Y * (h - 0.059) + Z * 738.74 for dx, _, h in coupes]
    for i, p in enumerate(courbe[1:], 1):
        _face(
            g,
            o,
            [courbe[i - 1], p, fond[i], fond[i - 1]],
            melange("c48c53", r.uniform(0.86, 1.12)),
        )
        if abs(p.x + 1640) > 1.1:
            for _ in range(5):
                q = p.lerp(courbe[i - 1], r.random()).lerp(
                    fond[i], r.uniform(0.04, 0.63)
                )
                _joint(o, q, 0, r, r.uniform(0.096, 0.295))
    for k in range(96):
        x, z = r.uniform(-1651.8, -1626.7), r.uniform(743.67, 746.96)
        e = 0.08 + r.random() ** 3 * 0.777
        g.poser(
            "Gres" + str(k % 3),
            g.sol(x, z, -0.052 * e),
            k * 2.39,
            (1.17 * e, 0.796 * e, e),
        )


def _contrefort(g, o, r, x, z, largeur, epaisseur, hauteur, angle):
    # Les épaules de chaque aiguille sont contenues dans un disque.
    # Les points V1 sont distants de 5 m au plus. Garder la demi-corde
    # en réserve pour que même le milieu du segment reste dégagé.
    trajet = g.carte.pistes["vallon"] + g.carte.pistes["desert"]
    libre = min(hypot(a - x, b - z) for a, b, _ in trajet) - 2.5 - 4.0
    if libre < 3.0:
        return
    u, _, n = rotation(angle)
    p = X * x + Z * z
    n_som = 15
    a = r.uniform(-0.164, 0.164)
    bord = []
    for i in range(n_som):
        b = a + tau * (i + r.uniform(-0.211, 0.211)) / n_som
        v = cos(b) * largeur * u + sin(b) * epaisseur * n
        bord.append(v * r.uniform(0.747, 1.121))
    # Les pieds vont sous le contact le plus bas du pourtour pour ne
    # laisser aucun jour sous les blocs placés en travers d'une pente.
    cote = min(g.sol(x + v.x, z + v.z).y for v in bord)
    haut = max(hauteur, cote + 3.4)
    h = haut - cote
    base = cote - 2.0 - h * 0.22
    derive = u * largeur * r.uniform(-0.194, 0.194) + n * epaisseur * r.uniform(
        -0.138, 0.256
    )
    pente = [0.039 * cos(i * tau / n_som) + 0.031 * sin(i * 1.17) for i in range(n_som)]
    facteur = min(1.0, libre / (1.36 * max(v.length for v in bord) + derive.length))
    if facteur < 0.21:
        return
    derive *= facteur
    bord = [v * facteur for v in bord]
    h *= 0.49 + 0.51 * facteur
    haut = cote + h
    tassement = r.uniform(0.71, 1.02)
    talon = r.uniform(0.84, 1.05)
    # Les lits clairs s'amenuisent sur les piliers les plus exposés.
    courbe = None
    for indice, (rel, rayon, ton) in enumerate(
        [
            (-1.0, 1.24, "914d37"),
            (0.106, 1.07, "884936"),
            (0.242, 0.972, "b66a40"),
            (0.267, 0.906, "d99350"),
            (0.289, 0.883, "8a4734"),
            (0.351, 0.926, "95563b"),
            (0.544, 0.872, "c57947"),
            (0.577, 0.871, "e4ad62"),
            (0.596, 0.824, "7c3929"),
            (0.631, 0.815, "a45b40"),
            (0.771, 0.847, "ab523b"),
            (0.805, 0.763, "ce7849"),
            (0.847, 0.817, "8b442d"),
            (0.876, 0.853, "b36448"),
            (0.986, 0.714, "dfa964"),
            (1.0, 0.616, "b98f54"),
        ]
    ):
        t = max(rel, 0.0)
        contour = []
        for i, v in enumerate(bord):
            lit = rel + 0.163 * sin(3.142 * t) * sin(x * 0.118 + z * 0.089 + i * 0.27)
            y = base if rel < 0 else cote + h * (lit + pente[i] * (0.624 + 0.376 * t))
            decal = rayon * ((1 - t) * talon + t * tassement) + 0.032 * sin(
                1.717 * indice + i * 0.879
            )
            if rel > 0:
                decal *= (
                    1.0
                    + 0.063 * sin(i * 0.93 + x * 0.277 + rel * 7.0)
                    + 0.069 * cos(i * 2.7 + rel * 13.0)
                )
            q = p + Y * y + v * decal + derive * t
            contour.append(q)
        if courbe:
            for i, q in enumerate(contour):
                points = [courbe[i], courbe[i - 1], contour[i - 1], q]
                _face(
                    g,
                    o,
                    points,
                    melange(ton, 0.879 + 0.096 * sin(2.15 * i) + r.random() * 0.171),
                )
                if indice in (4, 8, 11, 15) and r.random() < 0.28:
                    t = courbe[i].lerp(courbe[i - 1], r.random())
                    _joint(o, t, i, r, r.uniform(0.153, 0.583))
        courbe = contour
    sommet = p + derive + Y * haut
    for i, q in enumerate(courbe):
        _face(g, o, [sommet, q, courbe[i - 1]], "989947", MOUSSE)


def installer(g):
    _guet(g)
    _eboulis(g)
    r = Random(39546)
    # Deux versants. À gauche en venant d'Urbus, de longs talus et des
    # bancs en escalier, à droite des contreforts coupés de cheminées.
    chaines = [
        [
            (-1390, 687, 26, 17, 26),
            (-1432, 681, 22, 17, 25),
            (-1469, 691, 28, 16, 27),
            (-1508, 721, 21, 16, 23),
            (-1530, 747, 27, 18, 24),
            (-1554, 774, 18, 14, 24),
            (-1581, 809, 28, 24, 24),
            (-1618, 816, 31, 20, 22),
            (-1665, 822, 37, 22, 25),
            (-1710, 834, 31, 17, 23),
        ],
        [
            (-1488, 602, 21, 18, 31),
            (-1518, 632, 22, 16, 33),
            (-1542, 648, 19, 17, 43),
            (-1564, 667, 24, 15, 37),
            (-1596, 690, 23, 17, 42),
            (-1620, 695, 18, 17, 38),
            (-1645, 692, 15, 17, 33),
            (-1679, 691, 23, 15, 43),
            (-1711, 691, 21, 13, 39),
        ],
    ]
    for rive, chaine in enumerate(chaines):
        for i, (x, z, largeur, epaisseur, hauteur) in enumerate(chaine):
            o = g.lot(f"GresSavane_Front{rive}_{i // 3}", "Ouest")
            a = -0.608 if x > -1575 else -0.119
            _contrefort(g, o, r, x, z, largeur, epaisseur, hauteur, a)
            for k in range(3):
                u = x + r.uniform(-0.84, 0.84) * largeur
                v = z + r.uniform(0.58, 1.37) * epaisseur * (1 if rive else -1)
                e = largeur * r.uniform(0.214, 0.517)
                if (u + 1640) ** 2 + (v - 735) ** 2 < 22**2 or (
                    -1696 < u < -1650 and 712 < v < 751
                ):
                    continue
                _contrefort(
                    g,
                    o,
                    r,
                    u,
                    v,
                    e,
                    e * r.uniform(0.691, 1.198),
                    hauteur * r.uniform(0.473, 0.814),
                    a + 0.243 * sin(k),
                )


def _eboulis(g):
    # Éventails au pied des deux fronts et poches de plantes entre les pierres.
    r = Random(661982)
    for i, (x, z, _) in enumerate(g.carte.pistes["vallon"][56:-2]):
        if i % 4 or x < -1626:
            continue
        for s in (-1, 1):
            o = g.lot("GresSavane_Eclats" + str(i // 33), "Ouest")
            a = -0.8 + r.uniform(-0.31, 0.27)
            u, _, n = rotation(a)
            centre = X * x + Z * z + s * n * r.uniform(14.0, 38.0)
            for j in range(32):
                q = centre + u * r.uniform(-14.0, 14.0) + n * r.uniform(-9.0, 9.0)
                if g.carte.mesure(q.x, q.z, g.carte.v) < 5.4:
                    continue
                p = g.sol(q.x, q.z)
                pente = max(
                    abs(g.sol(q.x + dx, q.z + dz).y - p.y)
                    for dx, dz in ((0.8, 0), (0, 0.8), (-0.8, 0), (0, -0.8))
                )
                if pente > 1.3:
                    continue
                e = 0.103 + r.random() ** 3 * 1.831
                if j % 5 == 1:
                    _joint(o, p - Y * 0.086, a, r, min(0.65, e))
                elif j % 2 == 0:
                    g.poser(
                        "GresEclats" + str(j % 3), p - Y * 0.04, r.random() * tau, e
                    )
                else:
                    ton = r.choice(["a96849", "955638", "a36f44", "cf9a64", "8d4636"])
                    o.boule(
                        p - Y * e * min(0.31, pente * 0.5),
                        (e, 0.423 * e, e * r.uniform(0.477, 0.936)),
                        ton,
                        ROC,
                        7,
                        4,
                        0.216,
                    )
                    if e > 0.84:
                        g.appuis.boule(
                            p - Y * 0.17 * e,
                            (0.92 * e, 0.423 * e, 0.643 * e),
                            "ffffff",
                            ROC,
                            6,
                            3,
                        )
