"""Travées, jardins suspendus et seuils de la tour. Formes partagées entre niveaux."""

from math import sin, cos, pi, tau
from random import Random

from ensembles_blender import anneau, radial, limbe
from maillage import (
    X,
    Y,
    Z,
    rotation,
    melange,
    BOIS,
    GRÈS,
    LAITON,
    LAMPE,
    ÉMAIL,
    FER,
    CUIVRE,
    ARDOISE,
    ÉTOFFE,
    PETALE,
    TRONC,
    VITRE,
    MOUSSE,
)


def famille(n):
    for k, g in enumerate(((1, 2, 9, 14), (3, 7, 17), (4, 12, 15), (5, 8, 16), (6, 13, 19), (10, 18, 20), (11,))):
        if n in g:
            return k
    raise ValueError(n)


def seuil(g, q, u, n, haut):
    """Le dormant bas demeure traversable dans les deux galeries en retour."""
    o = g.decor
    metal = g.metal
    teinte = g.col if haut else "ffce98"
    axes = (u, Y, n)
    for s in (-1, 1):
        a = q + u * 1.79 * s
        # Le petit arc en éventail porte la corniche, côté escalier.
        for i in range(3):
            b = a + n * (0.136 + i * 0.091)
            o.poutre(b + Y * (1.93 + 0.26 * i), b - u * s * (0.72 + 0.214 * i) + Y * 3.13, 0.098, metal, LAITON)
        for j in range(6):
            t = a + Y * (0.774 + 0.261 * j)
            o.fut(
                t,
                t + Y * 0.133,
                0.209,
                0.204,
                metal if j % 3 == 1 else "657c9b",
                LAITON if j % 3 == 1 else GRÈS,
                10,
            )
        g.contact.fut(a - Y * 0.08, a + Y * 3.1, 0.234, 0.192, "ffffff", n=8)
    if not haut:
        return
    fond = q - n * 0.091
    o.bloc(fond + Y * 1.577, (3.53, 3.225, 0.197), "263857", ARDOISE, axes)
    for s in (-1, 1):
        for j in range(5):
            p = fond + u * s * (0.181 + j * 0.325) + Y * 1.569 + n * 0.117
            o.bloc(p, (0.303, 3.075, 0.086), melange(g.ton, 0.784 + j * 0.042), ÉMAIL, axes)
        for h in (0.146, 0.445, 2.664, 2.969):
            t = fond + Y * h + u * s * 0.844 + n * 0.184
            o.bloc(t, (1.664, 0.074, 0.096), metal, LAITON, axes)
        o.bloc(fond + Y * 1.505 + u * s * 1.515 + n * 0.19, (0.082, 3.0, 0.093), metal, LAITON, axes)
    c = fond + Y * 1.607 + n * 0.226
    for r, e, m in ((1.302, 0.041, metal), (1.205, 0.022, teinte), (0.946, 0.045, metal), (0.383, 0.062, metal)):
        anneau(o, c, u, Y, r, e, m, LAITON if m == metal else LAMPE, 32)
    count = 6 + 2 * (g.p.n % 5)
    for j in range(count):
        a = pi * 0.5 + tau * j / count
        d = u * cos(a) + Y * sin(a)
        v = Y * cos(a) - u * sin(a)
        t = c + d * 0.379
        b = c + d * (1.241 if j % 2 == 0 else 0.943)
        o.face(
            [t, c + d * 0.724 + v * 0.189, b, c + d * 0.724 - v * 0.185], teinte if j % 2 == 0 else metal, ÉMAIL
        )
        o.poutre(t + n * 0.044, b + n * 0.044, 0.043, metal, LAITON)
        o.boule(c + d * 1.11, (0.062, 0.062, 0.062), teinte, LAMPE, 6, 3)
    o.boule(c, (0.284, 0.284, 0.284), teinte, LAMPE, 12, 6)
    o.bloc(q + Y * 1.517 + n * 0.179, (0.043, 3.04, 0.132), teinte, LAMPE, axes)
    for s in (-1, 1):
        for k in range(2):
            t = q + u * (2.259 + k * 0.429) * s + Y * 1.88 + n * 0.149
            o.bloc(t, (0.345, 3.386 - k * 0.91, 0.161), g.ton, GRÈS, axes)
            o.bloc(t + n * 0.117, (0.069, 2.792 - k * 0.83, 0.067), metal, LAITON, axes)


def verriere(g, centre):
    o = g.decor
    c = centre + Y * 8.755
    k = famille(g.p.n)
    r = 2.54 + 0.326 * (g.p.n % 3)
    count = 10 + 2 * (k % 4)
    for j in range(count):
        a = tau * j / count
        u = radial(a)
        v = radial(a + tau / count)
        w = radial(a + pi / count)
        t = c + u * r
        b = c + v * r
        o.face([c, t, b], g.col if j % 2 else "c3e5ff", LAMPE)
        o.poutre(c - Y * 0.04, t - Y * 0.04, 0.073, g.metal, LAITON)
        d = c + w * (r * 0.644) - Y * 0.051
        for f in (u, v):
            o.poutre(c + f * r - Y * 0.055, d, 0.067, "39495d", FER)
        o.poutre(c + u * r - Y * 0.087, c + u * 5.69 - Y * 0.084, 0.134, g.metal, LAITON)
        if j % 2:
            continue
        p = c + u * (r + 0.99)
        h = 0.911 + 0.235 * (j % 3)
        o.fut(p, p - Y * h, 0.034, 0.024, g.metal, LAITON, 5)
        o.fut(p - Y * h, p - Y * (h + 0.424), 0.156, 0.027, g.col, LAMPE, 6)
        o.fut(p - Y * h, p - Y * (h - 0.126), 0.211, 0.042, g.metal, LAITON, 7)
    for rayon in (r * 0.275, r - 0.03, r + 0.192, r + 1.02):
        anneau(o, c - Y * 0.087, X, Z, rayon, 0.077, g.metal, LAITON, 40)
    g.eclairer(c - Y * 1.336, g.col, 12.94, 4.52)


def rampe(g, a, b, u, axe):
    o = g.decor
    for i in range(4):
        t = a.lerp(b, (i + 0.47) / 4)
        g.eclairer(t + Y * 1.717, g.col if i == 3 else "ffcb84", 5.91, 1.37)
    for s in (-1, 1):
        v = axe * 1.99 * s
        for j in range(8):
            f = a.lerp(b, j / 8) + v
            d = a.lerp(b, (j + 1) / 8) + v
            m = (f + d) * 0.5
            for k in (f, d):
                o.poutre(k + Y * 0.593, m + Y * 0.257, 0.057, g.metal, LAITON)
                o.poutre(k + Y * 0.593, m + Y * 0.939, 0.055, g.metal, LAITON)
            o.boule(
                m + Y * 0.616,
                (0.112, 0.141, 0.112),
                g.col if j % 2 else g.metal,
                LAMPE if j % 2 else LAITON,
                7,
                4,
            )
        for i in (0, 4, 8):
            p = a.lerp(b, i / 8) + v
            for h, r, t, w in [
                (0, 0.168, 0.828, 0.104),
                (0.812, 0.171, 0.887, 0.182),
                (0.874, 0.151, 1.062, 0.146),
                (1.07, 0.152, 1.222, 0.086),
            ]:
                o.fut(p + Y * h, p + Y * t, r, w, g.metal, LAITON, 10)
            o.boule(p + Y * 1.299, (0.128, 0.175, 0.128), g.col, LAMPE, 9, 5)


def vigne(o, origine, hauteur, r, tons, lum, epines=False):
    a = origine
    for i in range(1, 9):
        b = (
            origine
            + Y * (-hauteur * i / 8)
            + X * (sin(i * 0.981 + hauteur * 3) * 0.131)
            + Z * (0.105 * sin(i * 1.33))
        )
        o.fut(a, b, 0.038, 0.028, "6f503e", TRONC, 5)
        for s in (-1, 1):
            t = b + X * s * r.uniform(0.205, 0.324) + Z * r.uniform(0.108, 0.28) - Y * 0.141
            if epines:
                o.fut(b, t, 0.073, 0.004, "c67363", CUIVRE, 5)
            else:
                limbe(
                    o,
                    [b, b.lerp(t, 0.347) + Y * 0.146, t, b.lerp(t, 0.411) - Y * 0.11],
                    r.choice(tons),
                    souffle=0.0,
                )
        if i in (3, 7) or r.random() < 0.111:
            for j in range(5):
                d = X * cos(j * tau / 5) + Y * sin(j * tau / 5)
                t = b + Z * 0.095 + d * 0.081
                o.boule(t, (0.066, 0.066, 0.048), lum, PETALE, 5, 3)
            o.boule(b + Z * 0.14, (0.05, 0.05, 0.05), "ffcc62", LAMPE, 5, 3)
        a = b


def herbier(o, n):
    r = Random(4012 + n)
    tons, lum = {
        4: (["508059", "7baf64", "4a7849"], "f1d8dd"),
        12: (["a98742", "9fab4b", "ebb25a"], "f9be51"),
        15: (["703b4a", "574151", "ac5768"], "ff7181"),
    }[n]
    for j in range(5):
        a = X * (j - 2) * 0.572 + Y * 4.162
        vigne(o, a, r.uniform(1.002, 2.672), r, tons, lum, n == 15 and j % 2)
        o.fut(a, a - Y * 0.106, 0.311, 0.256, tons[1], MOUSSE, 6)


def niche(o, k):
    orfin = ["e0ba85", "d59a50", "c1ae66", "b4bfe2", "be945b", "d6ad7a", "c78e60"][k]
    col = ["65e1fa", "ffaa60", "91c678", "bdc9ff", "99aeff", "ffb897", "fad09d"][k]
    fond = ["394872", "703b2c", "264534", "443266", "192552", "7b2f3b", "68473b"][k]
    r = Random(7610 + k)
    t = Y * 1.912 + Z * 0.071
    o.bloc(t, (2.75, 3.066, 0.114), fond, BOIS if k == 6 else ARDOISE)
    for s in (-1, 1):
        a = t + X * s * 1.384 + Z * 0.069
        o.bloc(a, (0.144, 3.252, 0.264), "80644c" if k == 6 else "64758a", BOIS if k == 6 else GRÈS)
        for i in (-1, 1):
            o.bloc(a + Y * i * 1.366, (0.246, 0.155, 0.31), orfin, LAITON)
        o.bloc(
            t + Y * s * 1.523, (3.061, 0.158, 0.424), "675445" if k == 6 else "8691aa", BOIS if k == 6 else GRÈS
        )
        o.bloc(t + Y * s * 1.449 + Z * 0.18, (2.876, 0.064, 0.08), orfin, LAITON)
    if k == 6:
        for i in range(5):
            a = t + Y * (i * 0.556 - 1.383) + Z * 0.168
            o.bloc(a, (2.648, 0.059, 0.391), "7b4e39", BOIS)
            for j in range(15):
                h = r.uniform(0.31, 0.499)
                b = a + X * (j - 7) * 0.169 + Y * (h * 0.5 + 0.019)
                o.bloc(
                    b, (0.157, h, 0.292), r.choice(["335867", "773f36", "577464", "a17847", "612f38"]), ÉTOFFE
                )
                if j % 3:
                    o.bloc(b + Y * 0.062, (0.161, 0.031, 0.309), orfin, LAITON)
        return
    a = t + Z * 0.116
    if k in (0, 3):
        for i in range(3):
            p = a + X * (i - 1) * 0.84
            h = 1.33 - 0.198 * abs(i - 1)
            for s in (-1, 1):
                q = p + X * 0.342 * s
                o.face([p - Y * h, q - Y * (h - 0.412), q + Y * (h - 0.366), p + Y * h], col, VITRE)
                for j in (-1, 1):
                    o.poutre(p + Y * h * j, q + Y * (h - 0.391) * j, 0.065, orfin, LAITON)
                o.poutre(q - Y * (h - 0.391), q + Y * (h - 0.391), 0.062, orfin, LAITON)
            o.bloc(p + Z * 0.026, (0.045, h * 1.927, 0.067), orfin, LAITON)
            o.boule(p + Z * 0.054, (0.124, 0.225, 0.093), col, LAMPE, 6, 4)
    elif k == 5:
        for i in range(3):
            p = a + X * (i - 1) * 0.811 + Y * 1.379
            for j in range(4):
                x = p + X * (j - 2) * 0.192 + Z * (0.061 * sin(j * 2.39))
                y = p + X * (j - 1) * 0.192 + Z * (0.061 * sin((j + 1) * 2.39))
                o.face(
                    [x, y, y - Y * (2.677 - 0.17 * abs(j - 1)), x - Y * (2.677 - 0.17 * abs(j - 2))],
                    ["724154", "345885", "873441"][i],
                    ÉTOFFE,
                )
            for s in (-1, 1):
                for h in (0.52, 1.01, 1.5):
                    b = p + Z * 0.127 - Y * h
                    o.poutre(b + X * s * 0.293, b - Y * 0.532, 0.049, orfin, LAITON)
            o.boule(p + Z * 0.136 - Y * 0.528, (0.124, 0.146, 0.069), col, ÉMAIL)
    else:
        count = [0, 8, 5, 0, 12][k]
        for j in range(count):
            angle = tau * j / count
            u = X * cos(angle) + Y * sin(angle)
            v = Y * cos(angle) - X * sin(angle)
            p = a + u * (1.21 if k != 4 else 0.939)
            o.face([a, a + u * 0.653 + v * 0.212, p, a + u * 0.653 - v * 0.212], col, ÉMAIL)
            o.poutre(a + u * 0.22, p, 0.071, orfin, LAITON)
            o.boule(a + u * 1.139 + Z * 0.067, (0.061, 0.061, 0.061), col, LAMPE, 6, 3)
        anneau(o, a, X, Y, 1.191, 0.046, orfin, LAITON, 28)
        if k == 4:
            anneau(o, a + Z * 0.049, rotation(0.936)[0], Y, 1.125, 0.027, orfin, LAITON, 32, rayon_v=0.781)
        o.boule(a + Z * 0.149, (0.283, 0.266, 0.156), col, LAMPE, 8, 4)


def travee(o, k):
    """Retombées des voûtes, baies libres jusqu'à 2,67 m sur la ligne de foulée."""
    cuivre = ["dbb984", "d3884d", "aa8b52", "abafd3", "c6904d", "e3bc66", "b78152"][k]
    pierre = ["557488", "98634c", "54674e", "697399", "353d63", "745166", "613e34"][k]
    couleur = ["8bdcfc", "ffc36d", "d7eb8c", "cbd7ff", "a4cbee", "ffb596", "ffbc74"][k]
    m = BOIS if k in (2, 6) else GRÈS
    if k == 6:
        for i in range(-2, 3):
            o.bloc(X * i + Y * 4.108, (0.182, 0.215, 2.788), pierre, m)
        o.bloc(Y * 3.911, (5.362, 0.196, 0.358), pierre, m)
    else:
        o.bloc(Y * 4.152, (5.346, 0.162, 0.641), pierre, m)
    for s in (-1, 1):
        p = X * (s * 2.519)
        o.bloc(p + Y * 1.791, (0.27, 3.54, 0.547), pierre, m)
        for h in (0.298, 2.511, 2.652):
            o.bloc(p + Y * h, (0.415, 0.129, 0.728), cuivre, LAITON)
        if k in (0, 1, 4):
            for r, e, a, c, mat in [(2.508, 0.19, 1.441, pierre, GRÈS), (2.322, 0.056, 1.345, cuivre, LAITON)]:
                anneau(o, Y * 2.574 + Z * s * 0.123, X, Y, r, e, c, mat, 20, 0.0, pi, rayon_v=a)
        else:
            t = p + Y * 2.652
            b = X * s * 0.974 + Y * 4.119
            o.poutre(t, b, 0.227, pierre, m, 0.463)
            o.poutre(t - X * s * 0.104, b - X * s * 0.124, 0.072, cuivre, LAITON)
            a = t.lerp(b, 0.472) + Y * 0.337
            o.boule(a, (0.233, 0.297, 0.257), cuivre, ÉMAIL, 7, 5)
        for j in range(3 if k == 3 else 1):
            t = X * (1.906 - j * 0.478) * s + Y * (3.46 + 0.238 * j)
            h = 0.476 + 0.091 * (j % 2)
            o.fut(t, t + Y * 0.64, 0.034, 0.036, cuivre, LAITON, 6)
            o.fut(t, t - Y * h, 0.112, 0.032, couleur, LAMPE, 5)
            o.fut(t, t + Y * 0.136, 0.178, 0.063, cuivre, LAITON, 7)
        if k == 5:
            a = p + Y * 2.388
            b = a - X * 0.514 * s
            o.poutre(a, b, 0.074, cuivre, LAITON)
            o.face([a, b, b - Y * 1.037, a - Y * 0.936], pierre, ÉTOFFE)
            o.poutre(b - Y * 1.037, a - Y * 0.936, 0.075, cuivre, LAITON)
    if k in (1, 4, 6):
        q = Y * 3.881
        o.boule(q - Y * 0.338, (0.161, 0.296, 0.161), couleur, LAMPE, 8, 4)
        anneau(o, q - Y * 0.338, X, Y, 0.337, 0.036, cuivre, LAITON, 17)


def plafond(o, k):
    """Entre deux arcades, une travée de 9 m ajustée à chaque galerie."""
    metal = ["c3c0a3", "e2a04b", "b7925b", "99c5dc", "d6ae6e", "dab175", "a97846"][k]
    pierre = ["487384", "86513e", "43584b", "43486c", "333c55", "674158", "633e2d"][k]
    couleur = ["61c3d6", "ffa742", "a3c35c", "b793e0", "adaefe", "f29563", "ffa852"][k]
    mat = BOIS if k in (2, 6) else GRÈS
    c = Y * 4.182
    for s in (-1, 1):
        p = c + X * s * 2.452
        # Une retombée franche au raccord de la voûte avec les murs.
        o.bloc(p - Y * 0.098, (0.387, 0.262, 8.94), pierre, mat)
        o.bloc(p - Y * 0.238, (0.413, 0.054, 8.937), metal, LAITON)
        for h in (-1, 1):
            t = p + Z * h * 4.396 - Y * 0.633
            if k in (0, 1, 3, 4):
                # Quart de nervure avec clef de voûte au centre.
                ligne = [t.lerp(c, j / 8.0) + Y * 0.133 * sin(pi * j / 8.0) for j in range(9)]
                o.courbe(ligne, 0.101, pierre, mat, n=6)
                o.courbe([m - Y * 0.084 for m in ligne], 0.028, metal, LAITON, n=5)
            else:
                o.poutre(t, t - s * X * 0.709 + Y * 0.617, 0.177, pierre, mat)
        if k in (1, 5, 6):
            o.bloc(c + X * s * 1.332 - Y * 0.028, (0.168, 0.167, 8.912), pierre, mat)
            o.bloc(c + X * s * 1.334 - Y * 0.123, (0.082, 0.041, 8.902), metal, LAITON)
        if k == 2:
            for j in range(-2, 3):
                q = p - X * s * 0.258 + Z * j * 1.721
                o.poutre(q - X * 0.297, q + X * 0.297, 0.114, pierre, BOIS)
                if (s + j) % 2 == 0:
                    vigne(
                        o,
                        q - Y * 0.11,
                        0.688 + 0.243 * cos(j * 3.4),
                        Random(185 + j + s),
                        ["40884b", "91a540", "697e3d"],
                        "f0bf6b",
                    )
        if k == 5:
            # Deux lés tendus, retombées à chaque clef, passepoils aux lisières.
            for j in range(12):

                def bord(i, x):
                    return (
                        c
                        + Z * (i / 12 - 0.5) * 8.799
                        + X * s * (1.281 + x)
                        - Y * (0.159 + 0.387 * sin(pi * i / 12) + 0.096 * cos(x * 2.0))
                    )

                a, b, d, e = bord(j, -0.751), bord(j, 0.751), bord(j + 1, 0.751), bord(j + 1, -0.751)
                o.face([a, b, d, e], "873145" if s == 1 else "223756", ÉTOFFE)
                o.poutre(a, e, 0.042, metal, LAITON)
                o.poutre(b, d, 0.042, metal, LAITON)
    if k in (2, 6):
        for j in range(-4, 5):
            p = c + Z * j * 1.031
            o.bloc(p - Y * 0.028, (4.872, 0.16, 0.173), pierre, BOIS)
    if k in (0, 1, 3, 4):
        for d in (1.088, 1.161):
            anneau(o, c - Y * 0.142, X, Z, d, 0.036, metal, LAITON, 28, rayon_v=d * 1.81)
        for i in range(8):
            a = tau * i / 8
            u = X * (1.08 * cos(a)) + Z * (1.93 * sin(a))
            o.poutre(c - Y * 0.129, c - Y * 0.129 + u, 0.041, metal, LAITON)
    o.fut(c - Y * 0.166, c + Y * 0.03, 0.619, 0.818, pierre, mat, 12)
    if k == 4:
        # Anneaux de la famille de l'observatoire, inclinés dans deux plans.
        for s in (-1, 1):
            anneau(o, c - Y * 0.442, X, (Z + Y * s * 0.41).normalized(), 0.789, 0.04, metal, LAITON, 24)
        o.boule(c - Y * 0.437, (0.206, 0.206, 0.206), couleur, LAMPE, 10, 5)
    elif k == 1:
        for i in range(3):
            p = c + radial(i * tau / 3) * 0.338
            o.fut(p - Y * 0.162, p - Y * 0.411, 0.019, 0.016, metal, LAITON, 6)
            o.fut(p - Y * 0.403, p - Y * 0.622, 0.106, 0.171, metal, LAITON, 10)
            o.boule(p - Y * 0.633, (0.087, 0.122, 0.087), couleur, LAMPE, 6, 3)
    else:
        o.fut(c - Y * 0.216, c - Y * 0.184, 0.438, 0.487, metal, LAITON, 12)
        o.boule(c - Y * 0.213, (0.398, 0.176, 0.398), couleur, LAMPE, 12, 4)


def contrefort(o, k):
    """Ressaut contre le parement, sans pilier ajouté aux embranchements."""
    metal = ["bcbfba", "dca669", "b69157", "bcbacb", "d1a96b", "c89255", "aa8241"][k]
    mur = ["526d79", "7d5649", "49594a", "626686", "4c5171", "614354", "6d4933"][k]
    pierre = BOIS if k in (2, 6) else GRÈS
    for h, l, ep, d, col, mat in (
        (0.168, 0.789, 0.332, 0.367, mur, pierre),
        (0.348, 0.762, 0.058, 0.381, metal, LAITON),
        (0.496, 0.621, 0.242, 0.287, mur, pierre),
        (1.949, 0.466, 2.73, 0.19, mur, pierre),
        (3.377, 0.516, 0.184, 0.284, metal, LAITON),
        (3.568, 0.665, 0.265, 0.32, mur, pierre),
        (3.745, 0.803, 0.116, 0.43, metal, LAITON),
        (3.966, 0.951, 0.336, 0.473, mur, pierre),
    ):
        o.bloc(Y * h + Z * (d * 0.5 - 0.011), (l, ep, d), col, mat)
    for s in (-1, 1):
        q = X * s * 0.136 + Z * 0.185
        if k % 2 == 0:
            o.fut(q + Y * 0.586, q + Y * 3.349, 0.06, 0.044, melange(mur, 1.245), pierre, 8)
        else:
            o.bloc(q + Y * 1.94, (0.049, 2.767, 0.044), metal, LAITON)
        for z in (-1, 1):
            a = Y * 1.913 + Z * 0.252
            o.poutre(a + X * s * 0.184, a + Y * z * 0.439, 0.038, metal, LAITON)
    o.boule(Y * 1.913 + Z * 0.236, (0.093, 0.204, 0.039), metal, ÉMAIL, 7, 4)


def pavement(o, k):
    """Mosaïque sertie, bords en réserve. Les chevrons passent au-dessus."""
    c = ["388493", "803d31", "426343", "43417c", "202955", "6c2e41", "42323e"][k]
    t = ["80dcca", "ec994b", "96c177", "9eacdc", "4489c8", "ed976b", "bb8452"][k]
    orfin = ["dfc79c", "e29b47", "d1b563", "d3d5ed", "d8b073", "dfa354", "dfbd88"][k]
    count = [8, 6, 9, 10, 12, 4, 7][k]
    q = Y * 0.008
    r = 2.607
    o.fut(q - Y * 0.006, q, r, r, c, ÉMAIL, count * 4, nuance=0.096)
    for rayon in (r - 0.042, r - 0.297, 0.421, 0.582):
        anneau(o, q + Y * 0.002, X, Z, rayon, 0.026, orfin, LAITON, 48)
    for j in range(count):
        u, _, v = rotation(tau * j / count)
        w = 1.96 * sin(pi / count)
        d = q + Y * 0.003
        a = d + u * 0.556
        b = d + u * (2.283 if k != 5 else 2.498)
        for s in (-1, 1):
            p = d + u * (1.256 + k * 0.067) + v * s * w * 0.687
            o.face([a, p, b], t if s > 0 else melange(t, 0.632), ÉMAIL)
            for x in (a, b):
                o.poutre(x, p, 0.029, orfin, LAITON)
        m = d + u * 2.433
        o.face([m + u * 0.098, m + v * 0.193, m - u * 0.098, m - v * 0.193], t, LAMPE)
        u = radial(tau * (j + 0.5) / count)
        for i in range(3):
            m = d + u * (1.265 + 0.341 * i)
            v = Y.cross(u)
            o.face([m + u * 0.158, m + v * 0.104, m - u * 0.158, m - v * 0.104], orfin, LAITON)
    o.boule(q + Y * 0.006, (0.335, 0.019, 0.335), t, ÉMAIL, 16, 5)


def atelier(o):
    r = Random(3234)
    for s in (-1, 1):
        for d in (-1, 1):
            p = X * 0.876 * s + Z * 0.436 * d
            o.fut(p, p + Y * 0.812, 0.107, 0.079, "76503b", BOIS, 8)
            o.fut(p + Y * 0.109, p + Y * 0.184, 0.121, 0.121, "bc8c44", LAITON, 9)
    for i in range(5):
        o.bloc(Y * 0.822 + Z * (i - 2) * 0.24, (2.285, 0.141, 0.233), "84543b", BOIS)
    for j in range(2):
        u, _, v = rotation(0.194 - j * 0.237)
        p = Y * 0.932 - X * j * 0.687
        for s in (-1, 1):
            t = p + u * 0.202 * s
            o.bloc(t, (0.401, 0.062, 0.541), "65322c", ÉTOFFE, (u, Y, v))
            o.bloc(t + Y * 0.034, (0.391, 0.044, 0.524), "edd8b3", ÉMAIL, (u, Y, v))
            for i in range(7):
                o.bloc(
                    t + Y * 0.061 + v * (i - 3) * 0.06,
                    (r.uniform(0.145, 0.318), 0.006, 0.012),
                    "685342",
                    FER,
                    (u, Y, v),
                )
    for j in range(3):
        q = X * (0.582 + 0.179 * j) + Y * 0.897 - Z * 0.113
        h = 0.441 + 0.111 * j
        o.fut(q, q + Y * h, 0.076, 0.064, "ffe0ac", ÉMAIL, 8)
        o.boule(q + Y * (h + 0.061), (0.046, 0.108, 0.043), "ffb234", LAMPE, 6, 4)
