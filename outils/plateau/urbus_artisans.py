"""Travail du bois, échoppes et mobilier public en bordure des rues d'Urbus."""

from math import atan2, sin, cos, pi, tau
from random import Random

from urbus_rues import dessert
from ensembles_blender import anneau, radial
from maillage import (
    X,
    Y,
    Z,
    rotation,
    melange,
    PLEIN,
    BOIS,
    GRÈS,
    LAITON,
    LAMPE,
    ÉMAIL,
    FER,
    ÉTOFFE,
    LIMBE,
    PETALE,
    ROC,
    VITRE,
    MOUSSE,
    CHAUX,
    TUILE,
    TERRE,
)

CHENE = "78503a"
DORE = "deb264"
FERRE = "53423c"


def balcon(o, p, u, n, large, laque):
    axes = u, Y, n
    o.bloc(p + n * 0.476, (large, 0.176, 1.108), CHENE, BOIS, axes)
    for s in (-1, 1):
        a = p + u * s * (large * 0.5 - 0.089)
        o.poutre(a - Y * 0.824, a + n * 0.849, 0.136, CHENE, BOIS)
        for k in range(5):
            q = a + n * (0.119 + 0.212 * k)
            o.fut(q, q + Y * 0.876, 0.037, 0.036, FERRE, FER, 6)
        o.poutre(a + Y * 0.923, a + n * 1.092 + Y * 0.923, 0.104, laque, BOIS)
    a = p + n * 0.984
    for h in (0.151, 0.918):
        o.bloc(a + Y * h, (large, 0.089, 0.123), laque, BOIS, axes)
    nb = int(large / 0.211)
    for i in range(nb + 1):
        t = a + u * (large - 0.166) * (i / nb - 0.5)
        o.fut(t, t + Y * 0.916, 0.034, 0.029, FERRE, FER, 6)
        if i % 2 == 0:
            o.boule(t + Y * 0.559, (0.069, 0.102, 0.069), DORE, LAITON, n=6, etages=3)
    for s in (-1, 1):
        a = p + u * s * (large * 0.341) + n * 0.719 + Y * 0.082
        o.fut(a, a + Y * 0.329, 0.243, 0.168, "9c543a", TERRE, 9)
        for k in range(8):
            b = a + Y * 0.365 + radial(k * 2.39) * 0.126
            o.boule(b, (0.145, 0.182, 0.142), "55753d" if k % 2 else "819444", LIMBE, 6, 3)
            o.boule(
                b + Y * (0.183 + 0.06 * sin(k)),
                (0.087, 0.084, 0.093),
                "ffa072" if k % 2 else "fff4c4",
                PETALE,
                5,
                3,
            )


def lucarne(o, h, toit, s, z, col, toi):
    # La joue disparaît sous le rampant et le faîtage garde un débord.
    q = X * 3.786 * s + Y * (h + toit * 0.253) + Z * z
    n = X * s
    u = -Z * s
    axes = u, Y, n
    o.bloc(q - n * 0.927 + Y * 0.498, (1.66, 1.431, 1.98), col, CHAUX, axes)
    o.face(
        [
            q - u * 0.827 + Y * 1.172 + n * 0.067,
            q + Y * 1.892 + n * 0.067,
            q + u * 0.827 + Y * 1.172 + n * 0.067,
        ],
        col,
        CHAUX,
    )
    for m in (-1, 1):
        a = q + u * 0.762 * m
        o.poutre(a - Y * 0.191 + n * 0.117, a + Y * 1.251 + n * 0.117, 0.109, CHENE, BOIS)
        b = q - n * 0.981 + Y * 1.948
        o.poutre(b, b + u * m * 1.008 - Y * 0.842, 0.139, toi, TUILE, 2.669)
        t = q + n * 0.343
        o.poutre(t + Y * 1.948, t + u * m * 1.008 + Y * 1.128, 0.134, CHENE, BOIS)
    o.bloc(q + Y * 0.591 + n * 0.142, (1.09, 1.14, 0.097), CHENE, BOIS, axes)
    o.bloc(q + Y * 0.568 + n * 0.193, (0.875, 0.895, 0.036), "648499", VITRE, axes)
    for a, b in [(0.068, 0.92), (0.932, 0.066)]:
        o.bloc(q + Y * 0.573 + n * 0.221, (a, b, 0.066), CHENE, BOIS, axes)
    o.bloc(q + n * 0.217 + Y * 0.062, (1.307, 0.109, 0.42), CHENE, BOIS, axes)


def pignon(o, i, h, toit, ton, tuile, col, laque, boutique):
    for s in (-1, 1):
        for d in (-1, 1):
            t = X * 4.838 * s + Z * 4.161 * d
            o.poutre(t + Y * 3.418, t + Y * 4.648 - X * s * 1.109, 0.137, ton, BOIS)
            o.poutre(t + Y * (h - 0.083), t + Y * (h - 1.189) - X * s * 0.788, 0.123, ton, BOIS)
        if i in (0, 1, 3, 6):
            for z in (-1.939, 1.932) if i in (1, 6) else (-0.22,):
                if z < -1 and s > 0:
                    continue
                lucarne(o, h, toit, s, z, col, tuile)
        if i in (2, 4, 7):
            p = Y * (h + toit * 0.344) + Z * (4.15 * s)
            o.fut(p, p + s * Z * 0.116, 0.531, 0.511, "385a68", ÉMAIL, 16)
            anneau(o, p + s * Z * 0.131, X, Y, 0.544, 0.094, ton, BOIS, 16)
            for k in range(6):
                u = X * cos(pi * k / 3) + Y * sin(pi * k / 3)
                o.poutre(p + s * Z * 0.138, p + s * Z * 0.138 + u * 0.525, 0.071, ton, BOIS)
        if i % 3 == 2:
            p = Z * s * 4.616 + Y * (h + toit)
            o.fut(p, p + Y * 0.814, 0.121, 0.046, ton, BOIS, 7)
            o.boule(p + Y * 0.767, (0.131, 0.203, 0.131), DORE, LAITON, 7, 4)
        if i in (2, 3, 4, 5, 7):
            balcon(o, Z * 4.0 * s + Y * 3.534, X * s, Z * s, 3.98 if i % 2 else 2.738, laque)
        if i in (2, 5, 7) or boutique:
            balcon(o, X * 5.0 * s + Y * 3.532, -Z * s, X * s, 4.817, laque)
    for i_face in range(4):
        u, _, n = rotation(pi * 0.5 * i_face)
        l = 4 if i_face % 2 == 0 else 5
        a = n * (l + 0.114)
        for s in (-1, 1):
            b = a + u * s * (4.771 if l == 4 else 3.891)
            o.bloc(b + Y * 1.873, (0.177, 3.282, 0.144), ton, BOIS, (u, Y, n))
            o.poutre(b + Y * 3.311, b + Y * 2.273 - u * 0.94 * s, 0.157, ton, BOIS)
            for h1 in (1.189, 3.128, h - 0.336):
                o.bloc(b + Y * h1, (0.276, 0.091, 0.206), FERRE, FER, (u, Y, n))
                o.boule(b + Y * h1 + n * 0.132, (0.047, 0.048, 0.048), DORE, LAITON, 6, 3)
        if l == 5:
            continue
        if not boutique and i % 3:
            for d in (-1, 1):
                b = a + u * 1.13 * d + Y * 2.599
                o.poutre(b, b + n * 1.062 - Y * 0.054, 0.121, ton, BOIS)
                o.poutre(b - Y * 0.697, b + n * 0.743, 0.118, ton, BOIS)
                o.bloc(b + Y * 0.141, (0.183, 0.678, 0.186), ton, BOIS, (u, Y, n))
            for j in range(9):
                p = a + Y * 3.059 + u * (j - 4) * 0.304
                o.poutre(p, p + n * 1.216 - Y * 0.561, 0.136, tuile, TUILE, 0.31)
        if (i + i_face) % 2 == 0 or boutique:
            a += u * 1.481 + Y * 2.338
            o.poutre(a, a + n * 0.622, 0.057, FERRE, FER)
            t = a + n * 0.527 - Y * 0.41
            o.fut(t, t + Y * 0.321, 0.112, 0.156, "ffd892", LAMPE, 6)
            o.fut(t + Y * 0.295, t + Y * 0.461, 0.207, 0.043, FERRE, FER, 6)
            o.fut(t - Y * 0.091, t, 0.057, 0.136, FERRE, FER, 6)
            for k in range(4):
                b = t + radial(k * pi / 2) * 0.128
                o.fut(b, b + Y * 0.317, 0.016, 0.014, FERRE, FER, 4)


def boulange(o):
    """Ouverture du comptoir sur la venelle orientale indiquée par le chemin sucre."""
    t = X * 5.106
    u, n = -Z, X
    axes = u, Y, n
    for i in range(18):
        p = t + Y * 3.236 + u * (i - 8.5) * 0.417
        b = p + n * 1.223 - Y * 0.576
        ton = "f5dfb2" if i % 2 else "b14d57"
        o.poutre(p, b, 0.087, ton, ÉTOFFE, 0.422)
        o.bloc(b - Y * 0.105, (0.414, 0.253, 0.063), ton, ÉTOFFE, axes)
        o.boule(b - Y * 0.238, (0.042, 0.125, 0.213), ton, ÉTOFFE, 6, 3)
    for s in (-1, 1):
        p = t + u * 3.499 * s
        o.fut(p, p + Y * 2.934, 0.13, 0.106, CHENE, BOIS, 9)
        o.poutre(p + Y * 2.695, p + Y * 2.695 + n * 1.37, 0.112, CHENE, BOIS)
        o.poutre(p + Y * 1.872, p + Y * 2.69 + n * 1.057, 0.083, CHENE, BOIS)
    o.bloc(t + n * 0.423 + Y * 0.556, (6.78, 1.078, 0.838), CHENE, BOIS, axes)
    o.bloc(t + n * 0.491 + Y * 1.075, (6.946, 0.157, 1.032), "dfb476", BOIS, axes)
    for j in range(18):
        a = t + u * (j - 8.5) * 0.371 + n * 0.876
        o.bloc(a + Y * 0.547, (0.338, 0.82, 0.078), "935537" if j % 2 else "a26b42", BOIS, axes)
        for h in (0.265, 0.874):
            o.boule(a + Y * h + n * 0.057, (0.039, 0.038, 0.041), DORE, LAITON, 6, 3)
    for j in range(4):
        a = t + u * (j - 1.5) * 1.624 + n * 0.596 + Y * 1.16
        o.bloc(a, (1.53, 0.036, 0.676), "755d4d", BOIS, axes)
        for k in range(8):
            b = a + u * (k % 4 - 1.5) * 0.347 + n * (k // 4 - 0.5) * 0.291 + Y * 0.107
            dessert(o, b, j, k)
    # Une part de gâteau à la cerise se voit depuis les deux bouts de la rue.
    a = t + u * 3.46 + n * 1.308 + Y * 3.45
    o.poutre(a - n * 1.483, a + n * 0.772, 0.088, FERRE, FER)
    for s in (-1, 1):
        q = a + n * 0.284 * s
        o.poutre(q, q - Y * 0.578, 0.026, DORE, LAITON)
    a -= Y * 0.842
    o.fut(a - u * 0.082, a + u * 0.082, 0.514, 0.514, "803f43", BOIS, 20)
    for s in (-1, 1):
        b = a + u * 0.091 * s
        anneau(o, b, n, Y, 0.477, 0.043, DORE, LAITON, 24)
        for j in range(3):
            o.bloc(
                b + Y * (j - 1) * 0.097,
                (0.062, 0.092, 0.524 - 0.032 * j),
                "ffe1a1" if j != 1 else "cf555c",
                ÉMAIL,
                axes,
            )
        o.boule(b + Y * 0.218 + u * 0.038 * s, (0.092, 0.074, 0.071), "ff7357", ÉMAIL, 8, 4)


def roue(o, a, u):
    n = u.cross(Y)
    o.fut(a - n * 0.138, a + n * 0.139, 0.112, 0.112, CHENE, BOIS, n=9)
    for i in range(10):
        d = u * cos(i * tau / 10) + Y * sin(i * tau / 10)
        o.poutre(a, a + d * 0.557, 0.048, CHENE, BOIS)
    anneau(o, a, u, Y, 0.566, 0.071, "9f6239", BOIS, 16)
    anneau(o, a, u, Y, 0.628, 0.034, FERRE, FER, 20)


def barrique(o, t):
    for h, k, r0, r1 in [(0, 0.471, 0.273, 0.351), (0.471, 0.948, 0.351, 0.271)]:
        o.fut(t + Y * h, t + Y * k, r0, r1, "a06537", BOIS, 12, nuance=0.134)
    for h, r in ((0.09, 0.301), (0.328, 0.338), (0.614, 0.337), (0.857, 0.31)):
        o.fut(t + Y * h, t + Y * (h + 0.051), r, r, "654e43", FER, 12)
    o.fut(t + Y * 0.949, t + Y * 0.981, 0.263, 0.259, "a9774a", BOIS, 12)


def charrette(o):
    for s in (-1, 1):
        roue(o, Z * s * 0.844 + Y * 0.646, X)
        o.poutre(
            Z * s * 0.533 + Y * 0.809 - X * 1.226, Z * s * 0.481 + Y * 0.519 + X * 2.273, 0.129, CHENE, BOIS
        )
        o.poutre(Z * s * 0.482 + Y * 0.498 + X * 2.134, Z * s * 0.474 + Y * 0.14 + X * 2.266, 0.128, CHENE, BOIS)
    for i in range(8):
        o.bloc(X * (i - 3.5) * 0.304 + Y * 0.807, (0.292, 0.113, 1.502), "be894a", BOIS)
    for s in (-1, 1):
        for j in range(3):
            o.bloc(Z * s * 0.731 + Y * (0.924 + j * 0.177), (2.433, 0.145, 0.116), "975b39", BOIS)
        for d in (-1, 1):
            a = Z * 0.771 * s + X * d * 1.118
            o.bloc(a + Y * 1.108, (0.113, 0.782, 0.116), CHENE, BOIS)
            o.boule(a + Y * 1.498, (0.061, 0.062, 0.061), DORE, LAITON, 5, 3)
    for i in range(3):
        a = X * (i - 1) * 0.722 + Y * 0.887
        barrique(o, a + Z * 0.313)
        o.boule(a - Z * 0.309 + Y * 0.301, (0.318, 0.463, 0.299), "e4b46a", ÉTOFFE, 9, 5)
        o.fut(a - Z * 0.309 + Y * 0.658, a - Z * 0.309 + Y * 0.873, 0.056, 0.118, "b78f52", ÉTOFFE, 6)


def colonne_nord(g, o):
    """L032 situe un fût dégradé au nord. Le profil de rupture est propre à Urbus."""
    _, x, z, _ = g.plan["stations"][7]
    t = g.sol(x, z)
    debut = len(o.sommets)
    n = 14
    axes = [radial(pi / 2 + i * tau / n) for i in range(n)]

    def bande(lot, bas, haut, ton, mat=GRÈS):
        for i in range(n):
            j = (i + 1) % n
            lot.face([bas[i], haut[i], haut[j], bas[j]], ton, mat)

    def rang(h, rayon):
        return [t + Y * h + u * rayon for u in axes]

    # Un seul profil fermé. Un filet éclairé sur l'arête et un lit sombre
    # au fond des joints se lisent depuis les deux bouts de la rue.
    bas = rang(-0.679, 2.104)
    o.face(bas, "946246", GRÈS)
    for h, rayon, ton in [
        (0.386, 2.111, "ad7c55"),
        (0.441, 2.064, "dbac77"),
        (0.441, 1.940, "b78d64"),
        (0.623, 1.918, "9e6d50"),
        (0.687, 1.872, "d2a67a"),
        (0.687, 1.728, "b68460"),
        (1.214, 1.543, "b5865c"),
        (1.214, 1.722, "835737"),
        (1.333, 1.748, "c89262"),
        (1.381, 1.703, "e3be87"),
        (1.381, 1.551, "c49968"),
    ]:
        haut = rang(h, rayon)
        bande(o, bas, haut, ton)
        bas = haut

    # Les nervures sont taillées dans chaque tambour. Certaines ont sauté
    # au bord de la cassure, d'autres s'interrompent à mi-hauteur.
    for k, (h, r, fin, s, ton) in enumerate(
        [
            (1.381, 1.551, 2.956, 1.502, "c7a981"),
            (2.956, 1.502, 4.287, 1.461, "bfa07a"),
            (4.287, 1.461, 5.711, 1.416, "c6ab86"),
        ]
    ):
        for y, rayon, teinte in [
            (h + 0.063, r, "dbbc90"),
            (fin - 0.076, s, ton),
            (fin - 0.024, s - 0.047, "d8b68d"),
            (fin, s - 0.047, "916952"),
        ]:
            haut = rang(y, rayon)
            bande(o, bas, haut, teinte)
            bas = haut
        for i, u in enumerate(axes):
            if i in (0, 7, 9, 12) or (k == 2 and i in (3, 5)):
                continue
            v = u.cross(Y) * 0.098
            a = t + u * (r - 0.031) + Y * (h + 0.121)
            b = t + u * (s - 0.033) + Y * (fin - (0.531 if (i, k) in ((2, 1), (6, 2)) else 0.144))
            p = a + u * 0.117 + Y * 0.057
            q = b + u * 0.096 - Y * 0.081
            o.face([a - v, b - v, q, p], "d5b68f", GRÈS)
            o.face([p, q, b + v, a + v], "b79670", GRÈS)
            o.face([a - v, p, a + v], "8a6245", GRÈS)
            o.face([b - v, b + v, q], "e4c59c", GRÈS)

    # L'éclat manque côté rue. La lèvre haute et le cœur visible depuis
    # les ponts suivent deux lignes de fracture légèrement décalées.
    cotes = (6.92, 6.62, 6.508, 6.118, 6.26, 6.47, 6.43, 6.88, 6.91, 7.18, 7.502, 7.383, 7.11, 7.18)
    entailles = (0.03, 0.19, 0.08, 0.31, 0.16, 0.06, 0.13, 0.06, 0.08, 0.13, 0.07, 0.14, 0.07, 0.09)
    bord = [t + u * 1.417 + Y * (h - d) for u, h, d in zip(axes, cotes, entailles)]
    crete = [t + u * (1.417 - d) + Y * h for u, h, d in zip(axes, cotes, entailles)]
    bande(o, bas, bord, "b99b77")
    bande(o, bord, crete, "e3c18d", ROC)
    # L'appui simplifie le parement, mais reproduit la cassure en vol.
    pied = rang(-0.46, 1.952)
    g.appuis.face(pied, "ffffff")
    bague = rang(1.381, 1.68)
    bande(g.appuis, pied, bague, "ffffff", PLEIN)
    bande(g.appuis, bague, bord, "ffffff", PLEIN)
    bande(g.appuis, bord, crete, "ffffff", PLEIN)
    coeur = t + Y * 6.674 + X * 0.23 + Z * 0.188
    for i in range(n):
        face = [crete[i], coeur, crete[(i + 1) % n]]
        o.face(face, "cda676" if i in (1, 2, 5, 6, 9, 12) else "b18b67", ROC)
        g.appuis.face(face, "ffffff")
    assert min(p[0] for p in o.sommets[debut:]) > 3.90, "Socle sur le caniveau nord"

    # Trois amas, avec deux blocs aux arêtes blondes et des éclats plus bas.
    # Les débris affleurent au sol à l'est du caniveau, hors de la chaussée.
    debut = len(o.sommets)
    for j, (dx, dz, a, r, h) in enumerate(
        [
            (-1.18, -2.54, 0.38, 0.54, 0.30),
            (-0.66, -3.08, 0.75, 0.24, 0.14),
            (0.03, -2.57, 0.19, 0.38, 0.23),
            (0.55, -2.85, 1.74, 0.14, 0.11),
            (2.48, -0.75, 1.37, 0.56, 0.35),
            (3.09, -1.32, 0.63, 0.29, 0.18),
            (3.28, 0.08, 1.72, 0.18, 0.10),
            (0.44, 2.57, 0.83, 0.39, 0.25),
            (0.97, 3.16, 1.81, 0.16, 0.10),
            (-1.01, 2.82, 2.67, 0.49, 0.29),
            (-1.16, 3.35, 1.33, 0.24, 0.13),
        ]
    ):
        m = g.sol(x + dx, z + dz)
        u, _, v = rotation(a)
        coin = [u * i + v * k for i, k in [(-0.78, -0.55), (0.43, -0.65), (1, 0.16), (0.65, 0.61), (-0.94, 0.42)]]
        pied = [m + d * r - Y * 0.058 for d in coin]
        bord = [m + d * (0.87 * r) + Y * h * (0.75 + 0.17 * d.dot(u)) for d in coin]
        haut = [m + d * (0.71 * r) + Y * h * (0.91 + 0.17 * d.dot(u)) for d in coin]
        for i in range(5):
            o.face([pied[i - 1], bord[i - 1], bord[i], pied[i]], "a87956", ROC)
            o.face([bord[i - 1], haut[i - 1], haut[i], bord[i]], "dfb887" if j in (0, 4) else "be9063", GRÈS)
        o.face(haut[::-1], "ceaa7d" if j % 3 else "b98e64", ROC)
    assert min(p[0] for p in o.sommets[debut:]) > 4.10, "Débris sur le caniveau nord"


def mobilier(g):
    r = Random(2359)
    charrette(g.modele("Charrette"))
    o = g.modele("Cave")
    for p in (X * 0.31 + Z * 0.316, -X * 0.31 - Z * 0.318):
        barrique(o, p)
    for x, z, a in [(-6.66, 66.94, 1.386), (7.13, 102.8, -1.933), (-54.09, -38.1, -0.563)]:
        t = g.sol(x, z)
        g.poser("Charrette", t, a)
        g.corps(t + Y * 0.647, (2.456, 1.369, 1.673), a)
    for s in (-1, 1):
        for z in (55.237, 74.13, 94.08):
            p = g.sol(7.493 * s, z)
            g.poser("Cave", p, z * 0.644)
            g.corps(p + Y * 0.429, (1.061, 0.958, 1.064))
    # Les deux premiers câbles rejoignent des fûts de la rue du sud.
    o = g.lot("Artisans", "Place")
    for j in (0, 1, 3):
        q = g.sol(0.0, 61 + j * 12.73, 4.114)
        for k in range(19):
            a = k / 19
            b = (k + 1) / 19
            t = q + X * (a - 0.5) * 9.226 - Y * (0.479 * sin(a * pi))
            u = q + X * (b - 0.5) * 9.226 - Y * (0.479 * sin(b * pi))
            o.poutre(t, u, 0.024, CHENE, BOIS)
            v = (t + u) * 0.5
            w = v - Y * r.uniform(0.321, 0.523) + Z * r.uniform(0.055, 0.182)
            o.face([v - X * 0.173, w, v + X * 0.173], ["235c68", "e2a04b", "b34131", "fff0bf"][k % 4], ÉTOFFE)
    colonne_nord(g, o)
    # Habiller les arêtes des sept passerelles de pierres d'appareil et de bornes.
    for x, z in g.plan["ponts"]:
        u, _, n = rotation(atan2(z, x))
        for s in (-1, 1):
            t = Y * 40 + n * 0.783 * s
            o.poutre(t + u * 5, t + u * 146, 0.076, "d7ae6b", GRÈS)
            for i in range(6, 146, 4):
                p = t + u * i
                if i % 16 == 6:
                    o.fut(p, p + Y * 0.454, 0.097, 0.072, "986e49", FER, 6)
                    o.boule(p + Y * 0.482, (0.091, 0.134, 0.091), "f7cc85", LAMPE, 7, 4)
        for i in range(6, 146, 2):
            t = Y * 40.004 + u * i
            o.poutre(t + n * 0.791, t - n * 0.791, 0.026, "936642", GRÈS)
    for j in range(3):
        anneau(o, Y * 40.005, X, Z, 1.521 + j * 1.146, 0.035, "977854", LAITON, 48)
    for k in range(14):
        u = radial(k * pi / 7)
        o.poutre(u * 0.277 + Y * 40.01, u * 1.537 + Y * 40.01, 0.066, "d9b786", LAITON)


def parement(g):
    """Strates continues. Les lèvres des quatre entailles laissent le passage libre."""
    r = Random(1298)
    o = g.lot("Parement", "Couronne")
    for i in range(4):
        offset = i * pi * 0.5
        a = offset + 0.028
        while a < offset + pi * 0.5 - 0.029:
            angle = min(r.uniform(0.018, 0.056), offset + pi * 0.5 - 0.028 - a)
            haut = r.uniform(35.9, 39.83)
            n = radial(a)
            m = radial(a + angle)
            milieu = radial(a + angle * 0.5)
            ray = r.uniform(151.6, 154.1)
            teinte = r.choice(["b77b56", "d09468", "b88666", "bd8868", "c17d54"])

            def profil(t, k):
                ecart = 0.71 * sin(k * 0.21 + t * 3.0)
                rayon = ray + r.uniform(-0.347, 0.35) + ecart
                return [
                    n * 149.1 + Y * t,
                    n * rayon + Y * t,
                    milieu * (rayon + 1.052) + Y * (t + 0.13),
                    m * (rayon + 0.19) + Y * t,
                    m * 149.1 + Y * t,
                ]

            base = profil(-2.0, 0)
            for j, h in enumerate((0.17, 0.23, 0.54, 0.58, 0.716, 0.947, 1.0)):
                t = haut * h
                nxt = profil(t, j)
                ton = melange(teinte, (0.827, 0.91, 1.031, 1.186, 0.991, 1.121, 0.952)[j])
                for k in range(4):
                    o.face([base[k], base[k + 1], nxt[k + 1], nxt[k]], melange(ton, 1.0 + 0.037 * k), ROC)
                base = nxt
            for k in range(1, 4):
                o.face([base[0], base[k], base[k + 1]], "898640" if i % 2 else "a07c4a", MOUSSE)
            if r.random() < 0.681:
                b = milieu * ray + Y * haut
                o.boule(b, (2.479, 0.751, 2.192), "899242", MOUSSE, 9, 4, 0.153)
                g.poser(
                    "Retombee" + str(int(a * 31) % 3), b + milieu * 1.66, a, (1.0, r.uniform(0.392, 1.292), 1.0)
                )
            a += angle
        for s in (-1, 1):
            n = radial(offset)
            u = radial(offset - pi * 0.5)
            a = n * 151.71 + u * s * 4.781
            for j in range(4):
                q = a + u * s * (j * 1.374)
                h = r.uniform(12.12, 26.481)
                o.fut(q - Y * 1.45, q + Y * h, 1.484, 1.116, "b77a57", ROC, 8, nuance=0.137)
                o.boule(q + Y * h, (1.316, 0.381, 1.132), "978344", MOUSSE, 6, 3)
            for j in range(7):
                q = a + u * s * r.uniform(2.84, 8.482) + n * r.uniform(2.116, 5.432)
                o.boule(q, (1.071, 0.788, 0.914), "b87b4f", ROC, 7, 4, 0.162)
