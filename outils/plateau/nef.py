"""Marqueterie, retombées de verre et gradins du couronnement du premier plateau.

Les foyers et les appuis sont communs aux vues de la nef. Les courbes de
l'émail et la découpe des plaques sont calculées dans ce repère, sans image.
"""

from math import cos, sin, tau, pi

from maillage import V, X, Y, Z, GRÈS, BLOC, ÉMAIL, LAITON, ARDOISE, CHAUX, melange
from profils import tour

NUIT = "343446"
MARBRE = "8d88a9"
ACIER = "585c77"
ARGENT = "c1bde3"
FONTE = "323142"


def v(x, y, z):
    return V((x, y, z))


def transition(a, b, t):
    f = max(0.0, min(1.0, (t - a) / (b - a)))
    return f * f * (3.0 - 2.0 * f)


def largeur(z):
    """Le ruban de seuil rejoint le chemin de 5,83 m avant la dernière travée."""
    return 2.915 + 2.26 * transition(13.31, 16.97, z) * transition(41.8, 31.72, z)


def courbe(points, n=8):
    """Catmull-Rom fermé, sommet de départ non répété."""
    for i, b in enumerate(points):
        a, c, d = points[i - 1], points[(i + 1) % len(points)], points[(i + 2) % len(points)]
        for j in range(n):
            t = j / n
            yield b + 0.5 * t * (c - a + t * (2.0 * a - 5.0 * b + 4.0 * c - d + t * (3.0 * (b - c) + d - a)))


def tresse(o, z, contour, k, s, hauteur, interieur):
    points = []
    for j, (x, u) in enumerate(contour):
        h = 0.0193 + hauteur[j % len(hauteur)] * 0.0018
        if s < 0:
            h = 0.0391 - h
        points.append(v(x * s, h, u * s))
    formes = list(courbe(points))
    bandes = []
    for i, p in enumerate(formes):
        q = Y.cross(formes[(i + 1) % len(formes)] - formes[i - 1]).normalized()
        l = 1 + 0.096 * sin(i * tau / len(formes) + s * 2.7)
        profil = []
        for a in (-1.0, -0.752, 0.752, 1.0):
            r = p + q * (k * l * a)
            t = z + r.z + 0.127 * r.x * transition(20.3, 10.11, z)
            profil.append(v(r.x * largeur(t) / 2.915, r.y, t))
        bandes.append(profil)
    for i, b in enumerate(bandes):
        a = bandes[i - 1]
        for j in range(3):
            o.face(
                [a[j], b[j], b[j + 1], a[j + 1]], interieur if j == 1 else "efdfc3", ÉMAIL if j == 1 else LAITON
            )


def entrelacs(o):
    """Les boucles de cuir acajou passent alternativement sous les filets clairs."""

    def pt(s, z, d=0.0):
        return v(s * (largeur(z) - d), 0.0063, z)

    for i in range(160):
        a, b = -37.0 + i * 0.5, -36.5 + i * 0.5
        o.face([pt(-1, a), pt(-1, b), pt(1, b), pt(1, a)], "494c55", ÉMAIL)
        for s in (-1, 1):
            o.face(
                [p + Y * 0.0009 for p in (pt(s, a), pt(s, b), pt(s, b, 0.031), pt(s, a, 0.031))],
                "272634",
                ARDOISE,
            )
    # Une grande boucle en larme et deux retours de nœud. Les coordonnées
    # de hauteur aux croisements évitent le scintillement de deux émaux plats.
    aile = [
        (-2.482, 0.757),
        (-2.177, 1.301),
        (-1.234, 1.707),
        (-0.326, 1.879),
        (0.431, 1.32),
        (1.102, 0.542),
        (1.493, -0.471),
        (1.983, -0.674),
        (2.382, -0.311),
        (2.523, 0.047),
        (2.264, 0.521),
        (1.612, 0.671),
        (0.565, 0.266),
        (-0.422, -0.411),
        (-1.368, -0.745),
        (-2.12, -0.507),
        (-2.467, -0.067),
    ]
    coeur = [
        (-1.831, 0.248),
        (-1.527, 1.347),
        (-0.857, 1.997),
        (0.238, 2.135),
        (0.777, 1.926),
        (1.191, 1.353),
        (1.002, 0.563),
        (0.461, -0.067),
        (-0.448, -0.732),
        (-1.425, -1.167),
        (-1.996, -1.058),
    ]
    for j in range(17):
        z = 40.58 - 4.704 * j
        for s in (-1, 1):
            tresse(
                o,
                z,
                aile,
                0.226,
                s,
                [2, 2, 1, -1, -2, -2, 2, 1, -1, -2, -2, -2, 2, 2, -1, -2, 2],
                "914c3c" if s > 0 else "975442",
            )
            tresse(o, z, coeur, 0.139, s, [-1, -1, 1, 1, 1, 2, -2, -1, 1, 2, 1], "91504b")


def pierre(o, t, y0, y1, r, c, facettes=12):
    o.fut(t + Y * y0, t + Y * y1, r, r, c, GRÈS, facettes, nuance=0.082)


def pilier(o, t, h, index):
    """Socle plat, trois manchons de basalte et olive sur disque de pierre."""
    o.taille_douce(t + Y * 0.105, (1.839, 0.21, 1.839), ACIER, GRÈS, k=2, coupe=0.036)
    tour(
        o,
        t,
        [(0.207, 0.685), (0.26, 0.712), (0.299, 0.701), (0.327, 0.64), (0.341, 0.606)],
        MARBRE,
        GRÈS,
        24,
        boucher=True,
    )
    mi = 4.574 if index < 4 else 5.755
    # Le tronçon central s’affine puis reprend sa largeur dans le chapiteau.
    pierre(o, t, 0.322, 1.532, 0.585, "535674", 14)
    pierre(o, t, 1.53, 2.429, 0.543, "696b89", 8)
    tour(
        o,
        t,
        [(2.423, 0.49), (2.556, 0.478), (mi - 0.26, 0.407), (mi - 0.091, 0.423), (mi, 0.44)],
        "5b6081",
        GRÈS,
        22,
        doux=0.37,
        nuance=0.029,
    )
    pierre(o, t, mi - 0.072, mi + 0.032, 0.549, "35334f", 10)
    # L’olive des colonnes sous la verrière est plus basse et détachée du tailloir.
    retrait = 0.636 if index in (5, 6, 7) else 0
    haut = h - 1.865 - retrait
    pierre(o, t, mi + 0.027, haut, 0.588 if not retrait else 0.526, "9896ae", 8)
    saillant = h - 1.92 - retrait
    # Les arêtes et le joint de taille sont lisibles sur les huit faces.
    for a in range(8):
        u = (X * cos((a + 0.5) * pi / 4) + Z * sin((a + 0.5) * pi / 4)) * (0.547 if not retrait else 0.49)
        o.fut(t + u + Y * (mi + 0.049), t + u + Y * (haut - 0.018), 0.012, 0.014, "b5b2c8", GRÈS, 5)
    tour(
        o,
        t,
        [
            (saillant, 0.481),
            (saillant + 0.066, 0.55),
            (saillant + 0.163, 0.772),
            (saillant + 0.226, 0.788),
            (saillant + 0.25, 0.731),
            (saillant + 0.287, 0.326),
            (saillant + 0.339, 0.318),
            (saillant + 0.484, 0.526),
            (saillant + 0.632, 0.581),
            (saillant + 0.802, 0.55),
            (saillant + 0.939, 0.36),
        ],
        MARBRE,
        GRÈS,
        28,
        nuance=0.014,
        doux=0.537,
    )
    if retrait:
        pierre(o, t, saillant + 0.927, h - 1.081, 0.463, "5a576e", 12)
        o.bloc(t + Y * (h - 1.161), (1.411, 0.204, 1.367), NUIT, ARDOISE)
        o.bloc(t + Y * (h - 0.938), (1.639, 0.244, 1.659), ACIER, GRÈS)
    else:
        o.taille_douce(t + Y * (h - 0.929), (1.794, 0.208, 1.842), "9292ac", GRÈS, k=2, coupe=0.023)
    o.bloc(t + Y * (h - 0.752), (1.389, 0.226, 1.312), NUIT, ARDOISE)
    o.bloc(t + Y * (h - 0.531), (1.203, 0.258, 1.094), ACIER, GRÈS)
    if index < 4:
        # Deux chapiteaux intermédiaires dans la travée d'entrée.
        tour(
            o,
            t,
            [
                (5.613, 0.558),
                (5.757, 0.821),
                (5.811, 0.847),
                (5.863, 0.736),
                (5.977, 0.509),
                (6.217, 0.529),
                (6.447, 0.695),
                (6.509, 0.772),
                (6.597, 0.617),
            ],
            "807c99",
            GRÈS,
            26,
            boucher=True,
        )
        o.taille_douce(t + Y * 6.637, (1.897, 0.184, 1.753), "9897b6", GRÈS, k=2, coupe=0.023)
        tour(
            o,
            t,
            [(6.71, 0.587), (6.893, 0.743), (7.131, 0.82), (7.34, 0.66), (7.437, 0.578)],
            "514965",
            GRÈS,
            24,
            boucher=True,
        )
    if index < 3:
        # La galerie d'entrée montre deux bagues d'ombre sous son couronnement.
        pierre(o, t, h - 3.831, h - 3.791, 0.6, "625d75", 8)


def traverse(o, z, entraxe):
    """Traverse au tympan ajouré. Congés arrondis aux deux naissances."""
    for s in (-1, 1):
        o.bloc(v(7.042 * s, 11.685, z), (5.888, 0.678, 0.737), "777a90", GRÈS)
        o.bloc(v(entraxe * s, 11.047, z), (0.693, 0.684, 1.061), ACIER, GRÈS)
        # Les tirants changent de pente sur trois travées. Ils reposent sur
        # une console à la retombée du verre, sans empiéter sur le passage.
        if -33.0 < z < -9.0:
            debut = v(9.702 * s, 11.662, z + 0.083)
            if z > -14.0:
                fin = v(9.727 * s, 9.236, z + 3.646)
                # Le premier arc monte à la clef oblique devant le tympan.
                clef = v(7.033 * s, 12.211, z + 6.319)
                milieu = v(9.234 * s, 10.733, z + 4.696)
                for a, b in ((fin, milieu), (milieu, clef)):
                    o.poutre(a, b, 0.667, "85869e", GRÈS, 0.581)
                    o.poutre(a - X * (0.262 * s), b - X * (0.262 * s), 0.156, "c4c0db", GRÈS, 0.478)
                o.taille_douce(milieu, (0.681, 0.613, 0.629), MARBRE, GRÈS, coupe=0.082, k=2)
            elif z > -24.0:
                fin = v(9.713 * s, 8.396, z + 7.317)
            else:
                fin = v(9.72 * s, 8.932, z + 7.937)
            o.poutre(debut, fin, 0.453, "65617d", GRÈS, 0.9)
            o.poutre(debut - Y * 0.37, fin - Y * 0.37, 0.516, NUIT, GRÈS, 0.192)
            o.poutre(debut + Y * 0.373, fin + Y * 0.373, 0.485, MARBRE, GRÈS, 0.094)
            o.taille_douce(fin, (0.443, 0.724, 0.557), ACIER, GRÈS, coupe=0.054, k=2)
        for j in range(11):
            a, b = (j * pi / 22, (j + 1) * pi / 22)

            def p(t):
                return v(s * (3.747 + 0.36 * sin(t)), 11.341 + 0.365 * cos(t), z)

            m, n = p(a), p(b)
            for k in (-1, 1):
                u = Z * 0.368 * k
                o.face([m + u, n + u, v(n.x, 12.021, z) + u, v(m.x, 12.021, z) + u], MARBRE, GRÈS)
            o.face([m - Z * 0.368, m + Z * 0.368, n + Z * 0.368, n - Z * 0.368], NUIT, GRÈS)
    o.bloc(v(0, 11.864, z), (7.495, 0.323, 0.736), "6d6987", GRÈS)


def colonnade(g, o, ailes):
    for i in range(10):
        z = 38.2 - i * 9.94
        assise = 1.8 if z <= -42 else 0
        # Décrochement de la paire au droit des ailes. Le fût laisse visible le nez de marche.
        entraxe = 8.101 if i == 8 else 6.71
        for s in (-1, 1):
            t = v(entraxe * s, assise, z)
            h = 11.94 - assise
            g.contact.bloc(t + Y * h * 0.5, (1.45, h, 1.45), "ffffff")
            pilier(o, t, h, i)
            if i % 2 == 0:
                g.eclairer(t - X * s * 1.236 + Y * 4.17, "8994c1" if (i + s) % 3 else "bcb4e2", 10.9, 1.373)
        traverse(o, z, entraxe)
    for i in range(10):
        z = 38.0 - i * 10.0
        q = v(0, 12.148, z)
        ailes.face(
            [q - 10 * X - 5 * Z, q + 10 * X - 5 * Z, q + 10 * X + 5 * Z, q - 10 * X + 5 * Z],
            "d8ccff",
            uv=[(0, 0), (2, 0), (2, 1), (0, 1)],
        )
        g.eclairer(q - Y * 2.393, ["aab6d3", "8d86c4", "88a9d8"][i % 3], 15.7, 1.884)
        for s in (-1, 1):
            # La grande verrière tourne sans rupture dans les retombées.
            t = v(9.91 * s, 0.0, z)
            for y, h, mat in ((0.002, 1.17, False), (1.17, 12.202, True)):
                u = Z * 5
                q0 = t + Y * y
                q1 = t + Y * h
                (ailes if mat else o).face(
                    [q0 - u, q0 + u, q1 + u, q1 - u], "86829f", CHAUX, uv=[(0, 0), (1, 0), (1, 1), (0, 1)]
                )
    entrelacs(o)
    for j in range(1, 11, 2):
        g.eclairer(v(0, 2.452, 39.12 - j * 6.92), "adb1cc", 9.56, 0.578)


def eventails(g, o):
    """Deux quarts de tour de chaque côté de la voie axiale conservée."""
    dx = 1.813
    depart = v(0, 0, -37)
    sommet = v(0, 1.8, -42)
    g.contact.face([depart - X * dx, depart + X * dx, sommet + X * dx, sommet - X * dx])
    for i in range(10):
        q = depart.lerp(sommet, (i + 0.5) * 0.1)
        h = q.y + 0.074
        o.bloc(v(0, h * 0.5, q.z), (2 * dx, h, 0.497), "736d88", GRÈS)
        o.bloc(q + Y * 0.045 + Z * 0.225, (2 * dx, 0.066, 0.073), MARBRE, GRÈS)
    for s in (-1, 1):
        centre = v(s * dx, 0, -42)
        g.contact.face([depart + s * dx * X, sommet + s * dx * X, centre])
        # Une aile monte vers le palier en suivant le bord convexe.
        # Réserver 1,20 m d'accès depuis la salle avant la première contremarche.
        n = 10
        for i in range(n):

            def pt(k, r, y):
                a = 0.273 + k * (pi / 2 - 0.273) / n
                return centre + v(s * r * sin(a), y, r * cos(a))

            a = i * 1.8 / n
            b = (i + 1) * 1.8 / n
            y = (a + b) * 0.5 + 0.056
            r0, r1 = 0.295, 4.432
            h = (0.034, 0.061, 0.053)[i % 3]
            c = melange("8c98af", 0.956 + 0.075 * cos(i * 19.86))
            o.face([pt(i, r0, y), pt(i, r1, y), pt(i + 1, r1, y), pt(i + 1, r0, y)][::s], c, GRÈS)
            o.face([pt(i, r0, y - 0.211), pt(i, r1, y - 0.211), pt(i, r1, y), pt(i, r0, y)], ACIER, BLOC)
            o.face(
                [pt(i, r0, y - 0.018), pt(i, r1, y - 0.018), pt(i + h, r1, y + 0.001), pt(i + h, r0, y + 0.001)],
                "adbcd5",
                GRÈS,
            )
            for r in (r0, r1):
                o.face([pt(i, r, -0.042), pt(i + 1, r, -0.042), pt(i + 1, r, y), pt(i, r, y)], "454863", GRÈS)
                if i:
                    g.contact.face([pt(i, r, 0), pt(i + 1, r, 0), pt(i + 1, r, b), pt(i, r, a)])
                else:
                    g.contact.face([pt(i, r, 0), pt(i + 1, r, 0), pt(i + 1, r, b)])
            g.contact.face([pt(i, r0, a), pt(i, r1, a), pt(i + 1, r1, b), pt(i + 1, r0, b)])
        # Deux vasques de basalte encadrent la dernière travée.
        base = v(s * 8.101, 0, -36.653)
        o.taille_douce(base + Y * 0.065, (1.602, 0.135, 1.497), ACIER, GRÈS, k=2, coupe=0.021)
        tour(
            o,
            base,
            [
                (0.117, 0.681),
                (0.193, 0.694),
                (0.241, 0.644),
                (0.591, 0.591),
                (0.713, 0.447),
                (0.771, 0.451),
                (0.866, 0.383),
                (0.942, 0.603),
                (1.053, 0.686),
                (1.136, 0.682),
                (1.147, 0.598),
                (1.052, 0.501),
                (0.995, 0.02),
            ],
            "626387",
            GRÈS,
            20,
            boucher=True,
            nuance=0.061,
        )
        g.contact.bloc(base + Y * 0.071, (1.59, 0.138, 1.486), "ffffff")
        g.contact.fut(base, base + Y * 1.14, 0.672, 0.646, "ffffff", n=16)
        t = centre + X * 0.043 * s
        o.fut(t, t + Y * 1.841, 0.327, 0.276, NUIT, GRÈS, 18)
        g.contact.fut(t, t + Y * 1.811, 0.318, 0.288, "ffffff", n=12)
        for j in range(11):
            a = centre + Z * (0.211 + 0.428 * j)
            h = 1.83 * (1.0 - (0.211 + 0.428 * j) / 5.0)
            o.bloc(a + Y * (h * 0.5), (0.082, h, 0.418), ACIER, GRÈS)


def losange(o, p, r, l, ep, c):
    """Double filet plat. La frise latérale se prolonge au-delà du linteau."""
    for s in (-1, 1):
        a, b, d = p + X * (ep * s), p + Y * l * 0.5 + X * (r * s), p + Y * l + X * (ep * s)
        u = X * s * ep
        o.face([a - u, b - u, b + u, a + u], c, GRÈS)
        o.face([d - u, b - u, b + u, d + u], c, GRÈS)


def porte_haute(g, o):
    """Garder la largeur utile et le coude réel vers l'escalier. Vantaux ouverts en feuillure."""
    p = v(0, 1.807, -57.0)
    for s in (-1, 1):
        u = X * s
        # Piédroits, claveaux et murs irréguliers. Chacun a sa tranche.
        t = p + u * 1.956 + Z * 0.291
        o.bloc(t + Y * 2.35, (1.844, 4.71, 0.518), "474461", GRÈS)
        g.contact.bloc(t + Y * 2.35, (1.831, 4.71, 0.518), "ffffff")
        for a, b in ((1.013, 1.34), (1.834, 2.273)):
            for j in range(17):
                q = p + u * (a + b) * 0.5 + Y * (0.143 + 0.292 * j) + Z * 0.541
                o.taille_douce(
                    q,
                    (b - a - 0.006, 0.279, 0.107),
                    melange("605673", 0.945 + 0.082 * cos(j * 67)),
                    GRÈS,
                    k=2,
                    coupe=0.008,
                )
        for dx in (1.356, 1.816):
            q = p + u * dx + Z * 0.571
            o.bloc(q + Y * 2.418, (0.058, 4.828, 0.086), "837b96", GRÈS)
        o.bloc(p + u * 1.59 + Y * 2.415 + Z * 0.548, (0.383, 4.826, 0.092), "3e3951", ARDOISE)
        for j in range(7):
            a = p + u * 1.589 + Y * (0.046 + j * 0.714) + Z * 0.604
            losange(o, a, 0.132, 0.726, 0.023, "a094a8")
            losange(o, a + Y * 0.367 + Z * 0.005, 0.146, 0.707, 0.015, "81758a")
            o.face(
                [
                    a + Z * 0.012 + Y * (0.344 + y) + u * x
                    for y, x in ((0.05, 0), (0, 0.041), (-0.05, 0), (0, -0.041))
                ],
                ARGENT,
                GRÈS,
            )
        for axe, n in ((2.449, 14), (4.951, 24), (7.683, 23)):
            for j in range(n):
                y = (j + 0.5) * 0.534
                t = p + u * (axe + 0.017 * sin(17 * j)) + Y * y + Z * (0.535 if axe < 3 else 0.132)
                o.taille_douce(
                    t,
                    (0.517, 0.518, 0.26 if axe < 3 else 0.234),
                    melange("666784", 0.936 + 0.093 * sin(j * 91.73 + axe)),
                    GRÈS,
                    k=2,
                    coupe=0.019,
                )
        # Renfoncement latéral avant le fût à pans, plinthe en deux lits.
        t = p + u * 3.646 + Z * 0.371
        o.taille_douce(t + Y * 0.066, (1.106, 0.151, 0.981), MARBRE, GRÈS, k=2, coupe=0.028)
        o.fut(t + Y * 0.144, t + Y * 0.219, 0.461, 0.395, MARBRE, GRÈS, 16)
        pierre(o, t, 0.218, 1.206, 0.344, "4d495e", 14)
        pierre(o, t, 1.202, 1.983, 0.303, "747692", 8)
        tour(o, t, [(1.978, 0.261), (2.21, 0.242), (3.097, 0.231), (3.144, 0.294)], ACIER, GRÈS, 16)
        pierre(o, t, 3.126, 6.677, 0.315, "72738b", 8)
        g.contact.fut(t, t + Y * 6.677, 0.385, 0.329, "ffffff", n=12)
        # Les volets se replient dans le couloir et laissent les deux mètres libres.
        o.bloc(p + u * 1.087 + Y * 2.261 - Z * 0.592, (0.172, 4.518, 1.092), NUIT, BLOC)
        g.contact.bloc(p + u * 1.087 + Y * 2.261 - Z * 0.592, (0.172, 4.518, 1.092), "ffffff")
        g.eclairer(t + Y * 2.596 + Z * 1.254, "a5b4df", 6.4, 1.074)
    o.bloc(p + Y * 5.156 + Z * 0.26, (5.827, 0.452, 0.665), NUIT, BLOC)
    # Sur la rive du palier, les filets bleu-vert reviennent sur le nez de pierre.
    for j in range(-9, 10):
        t = p + X * (j * 0.511) + Z * 2.946
        o.taille_douce(
            t + Y * 0.039,
            (0.504, 0.097, 0.356),
            melange("78758e", 0.941 + 0.11 * cos(0.91 * j)),
            GRÈS,
            k=2,
            coupe=0.016,
        )
        if -3 <= j <= 1:
            for d in (-1, 1):
                u = t + X * 0.145 * d
                o.bloc(u + Y * 0.0885, (0.019, 0.003, 0.338), "529397", ÉMAIL)
                o.bloc(u + Y * 0.041 + Z * 0.179, (0.019, 0.077, 0.006), "5d8d9f", ÉMAIL)
    g.eclairer(p - Z * 3.858 + Y * 2.718, "93a5b8", 6.12, 0.962)
