"""Les vingt objets de rive. Chaque cabinet tient sur sa propre sellette, hors des axes."""

from math import cos, sin, pi, tau
from fabrique_blender import (
    X,
    Y,
    Z,
    point,
    radial,
    equerre,
    disque,
    anneau,
    GRÈS,
    FER,
    LAITON,
    ÉMAIL,
    LAMPE,
    BOIS,
)
from granit_blender import q
from tours_blender import dalle
from nacres_parures import conque, feuille, ENCRE, BLEU, JADE, OR, LAIT, PERLE, ROUGE, ETAIN


def greve(n, o, t, u, v, fil, verre):
    if n == 1:
        conque(o, t + Y * 1.532, u, Y, 0.973, fil, LAIT, verre, 13)
        for k in (-1, 1):
            o.courbe(
                [t, t + u * k * 0.72 + Y * 0.461, t + u * k * 0.942 + Y * 1.694],
                (0.172, 0.118, 0.049),
                fil,
                LAITON,
                7,
            )
        o.boule(t + Y * 1.486 + v * 0.49, (0.284,) * 3, verre, LAMPE, 10, 5)
    elif n == 2:
        for i, k in enumerate((-1, 1)):
            z = t + u * 0.536 * k + Y * (1.162 + 0.849 * i)
            o.fut(z - Y * 2.081 if i else z - Y * 1.217, z - Y * 0.078, 0.196, 0.098, JADE, FER, 9)
            o.fut(z - Y * 0.377, z, 0.138, 0.513, fil, LAITON, 14)
            disque(o, z, Y, 0.464, 0.036, PERLE, ÉMAIL, 16)
            for j in range(7):
                o.boule(z + radial(j * tau / 7) * 0.422 + Y * 0.11, (0.093, 0.147, 0.089), LAIT, GRÈS, 5, 3)
        o.courbe(
            [z - u * 0.42, z - u * 0.64 - Y * 0.31, z - u * 0.83 - Y * 0.849],
            (0.054, 0.041, 0.093),
            verre,
            LAMPE,
            7,
        )
    elif n == 3:
        z = t - u * 0.419
        o.boule(z + Y * 0.749, (0.603, 0.674, 0.614), fil, LAITON, 12, 6)
        o.fut(z + Y * 0.973, z + Y * 1.659, 0.491, 0.179, fil, LAITON, 10)
        o.courbe(
            [
                z + Y * 1.614,
                z + Y * 2.076,
                t + Y * 2.228,
                t + u * 0.667 + Y * 1.788,
                t + u * 0.667 + Y * 0.845,
            ],
            0.079,
            OR,
            LAITON,
            8,
        )
        o.fut(t + u * 0.667, t + u * 0.667 + Y * 0.953, 0.239, 0.317, JADE, ÉMAIL, 11)
        for j in range(4):
            anneau(o, t + u * 0.667 + Y * (1.034 + 0.153 * j), X, Z, 0.199, 0.037, fil, LAITON, 12)
        disque(o, z + Y * 0.812 + v * 0.564, v, 0.279, 0.133, ENCRE, FER, 13)
        disque(o, z + Y * 0.812 + v * 0.657, v, 0.218, 0.048, verre, LAMPE, 12)
    elif n == 4:
        for j in range(7):
            a = radial(j * 2.417)
            z = t + a * 0.326 + Y * 0.677
            e = t + a * 0.841 + Y * (1.811 + 0.486 * sin(j * 4.11))
            o.courbe([t, z, e], (0.161, 0.133, 0.056), LAIT, GRÈS, 7)
            for k in (-1, 1):
                h = z.lerp(e, 0.417) + a.cross(Y) * (0.284 * k) + Y * 0.378
                o.fut(z.lerp(e, 0.336), h, 0.087, 0.033, fil, LAITON, 6)
                o.boule(h, (0.123,) * 3, verre, LAMPE, 6, 3)
    else:
        for j in range(-4, 5):
            org = t + v * (j * 0.156)
            points = [
                org + u * 0.63,
                org + u * 0.187 + Y * 0.257,
                org - u * 0.542 + Y * 0.818,
                org - u * 0.718 + Y * 1.711,
                org + Y * (2.124 + 0.216 * cos(j)),
                org + u * 0.672 + Y * 1.951,
                org + u * 0.809 + Y * 1.514,
            ]
            o.courbe(
                points, (0.073, 0.161, 0.191, 0.174, 0.149, 0.124, 0.063), JADE if j % 2 else BLEU, ÉMAIL, 6
            )
            for k in (4, 5, 6):
                o.boule(points[k], (0.14, 0.154, 0.134), verre if j % 3 == 0 else LAIT, GRÈS, 6, 3)


def lagune(n, o, t, u, v, fil, verre):
    if n == 6:
        t1 = t + Y * 1.074
        o.fut(t, t1, 0.179, 0.093, fil, LAITON, 8)
        for j in range(19):
            a = radial(j * 2.439)
            feuille(
                o,
                t1,
                a.cross(Y),
                a * (0.948 if j < 10 else 0.459) + Y * (0.423 if j < 10 else 0.831),
                1.126,
                PERLE if j < 10 else LAIT,
            )
        o.boule(t1 + Y * 0.721, (0.377, 0.467, 0.377), verre, LAMPE, 10, 5)
    elif n == 7:
        for j in range(-4, 5):
            x = t + u * (j * 0.222)
            h = 1.293 + 1.092 * abs(j) / 4
            o.fut(x, x + Y * h, 0.107, 0.099, fil, LAITON, 9)
            disque(o, x + Y * h, Y, 0.083, 0.012, ENCRE, FER, 9)
            for y in (0.481, h - 0.151):
                disque(o, x + Y * y, Y, 0.126, 0.061, OR, LAITON, 9)
            o.bloc(x + v * 0.105 + Y * 0.747, (0.068, 0.217, 0.024), verre, LAMPE, equerre(u))
        for k in (-1, 1):
            a = t + Y * 0.229 + v * 0.16 * k
            o.poutre(a - u * 1.122, a + u * 1.122, 0.141, ENCRE, FER)
    elif n == 8:
        for j in range(7):
            z = t + Y * (0.367 + j * 0.258)
            rayon = 0.776 - 0.055 * (j - 2.7) ** 2
            o.fut(z - Y * 0.24, z + Y * 0.102, rayon * 0.721, rayon, fil, FER, 10)
            for i in range(8):
                r = radial(i * pi / 4 + j * 0.397)
                feuille(
                    o,
                    z + r * rayon,
                    r.cross(Y),
                    r * 0.422 - Y * 0.916,
                    0.386,
                    (JADE, ETAIN, BLEU)[(i + j) % 3],
                )
        o.boule(t + Y * 2.117, (0.236, 0.361, 0.237), verre, LAMPE, 9, 4)
    elif n == 9:
        o.courbe([t, t + Y * 0.816 + u * 0.192, t + Y * 1.556], (0.178, 0.137, 0.096), fil, BOIS, 9)
        for i in range(11):
            a = radial(i * 2.39)
            z = t + Y * 1.496
            haut = z + a * 0.465 + Y * (0.672 + 0.131 * sin(i))
            bout = z + a * 0.943 + Y * (0.565 * cos(i) - 0.481)
            o.courbe(
                [z, haut, z + a * 0.925 + Y * 0.376, bout], (0.091, 0.071, 0.044, 0.031), fil, LAITON, 6
            )
            for j in range(4):
                feuille(
                    o,
                    bout + Y * (j * 0.181),
                    a.cross(Y),
                    a * 0.617 - Y * 0.741,
                    0.333,
                    JADE if j % 2 else PERLE,
                )
            disque(o, bout - Y * 0.083, Y, 0.061, 0.17, verre, LAMPE, 7)
    else:
        for s in (-1, 1):
            for j in range(4):
                pts = [
                    t
                    + u * (k * 0.22)
                    + Y * (0.221 + j * 0.077 + 0.017 * k * k)
                    + v * (s * (0.244 + 0.049 * j) * (1 - (k / 5) ** 2))
                    for k in range(-5, 6)
                ]
                o.courbe(pts, 0.057, fil if j % 2 else OR, BOIS, 6)
            o.poutre(t + u * 0.191 * s, t + u * 0.191 * s + Y * 0.396, 0.141, ENCRE, FER)
        z = t + Y * 2.142
        o.poutre(t, z, 0.079, fil, BOIS)
        for j in range(6):

            def point_toile(i):
                return t + u * (0.138 * i) + Y * 0.793 + v * (0.132 * sin(i * 0.548))

            o.face([z, point_toile(j), point_toile(j + 1)], LAIT if j % 2 else JADE, ÉMAIL)
        o.boule(z, (0.109,) * 3, verre, LAMPE, 7, 3)


def nuit(n, o, t, u, v, fil, verre):
    if n == 11:
        o.fut(t, t + Y * 1.837, 0.654, 0.384, BLEU, GRÈS, 12)
        for h in (0.18, 0.82, 1.28, 1.82):
            disque(o, t + Y * h, Y, 0.723 - h * 0.112, 0.114, fil, LAITON, 14)
        o.boule(t + Y * 2.016, (0.399, 0.324, 0.399), verre, LAMPE, 11, 6)
        o.fut(t + Y * 2.247, t + Y * 2.555, 0.627, 0.041, ROUGE, ÉMAIL, 12)
        for j in range(8):
            x = t + radial(j * pi / 4) * 0.437
            o.poutre(x + Y * 1.841, x + Y * 2.269, 0.052, OR, LAITON)
    if n == 12:
        z = t + Y * 1.244
        for s in (-1, 1):
            a = t + v * (0.479 * s)
            o.poutre(a, a + Y * 1.273, 0.186, fil, FER)
            anneau(o, z + v * 0.193 * s, u, Y, 0.917, 0.058, fil, LAITON, 24)
        disque(o, z, v, 0.248, 1.216, OR, LAITON, 11)
        for j in range(12):
            b = j * pi / 6
            r = u * cos(b) + Y * sin(b)
            w = z + r * 0.931
            o.poutre(z, w, 0.067, fil, FER)
            o.bloc(w, (0.252, 0.172, 0.564), JADE if j % 2 else BLEU, ÉMAIL, (r, v.cross(r), v))
            disque(o, w + v * 0.277, v, 0.049, 0.043, verre, LAMPE, 6)
    if n == 13:
        for i in range(17):
            a = i * tau / 17.0
            z = t + u * 0.88 * cos(a) + Y * (1.232 + 0.959 * sin(a)) + v * 0.384 * sin(3 * a)
            o.boule(
                z,
                (0.154, 0.151, 0.149),
                (PERLE, fil, LAIT, verre)[i % 4],
                LAMPE if i % 4 == 3 else ÉMAIL,
                9,
                5,
            )
        disque(o, t + Y * 0.172, Y, 0.481, 0.337, fil, LAITON, 9)
        anneau(o, t + Y * 1.213, u, Y, 0.651, 0.036, OR, LAITON, 22)
        conque(o, t + Y * 1.19, u, Y, 0.448, OR, JADE, verre, 7)
    if n == 14:
        o.fut(t, t + Y * 2.226, 0.118, 0.074, fil, LAITON, 9)
        for i in range(13):
            r = radial(i * tau / 13)
            z = t + Y * 2.121 + r * 0.821
            o.poutre(t + Y * 2.419, z, 0.063, fil, FER)
            a = t + Y * 0.074 + r * 0.821
            o.poutre(z, a, 0.018, PERLE, ÉMAIL)
            for k in range(1, 4):
                o.boule(
                    a + Y * ((i * 1.731 + k * 0.661) % 1.937 + 0.018),
                    (0.057, 0.104, 0.057),
                    verre,
                    LAMPE,
                    6,
                    3,
                )
        disque(o, t + Y * 0.061, Y, 0.947, 0.137, BLEU, ÉMAIL, 17)
    if n == 15:
        for j in range(6):
            pts = [
                t + radial(j * tau / 6 + i * 0.377) * (0.177 + i * 0.048) + Y * (i * 0.136)
                for i in range(17)
            ]
            o.courbe(pts, [0.101 - 0.003 * i for i in range(17)], (fil, JADE, PERLE)[j % 3], ÉMAIL, 6)
            o.boule(pts[-1], (0.119,) * 3, verre, LAMPE, 7, 3)
        o.boule(t + Y * 1.946, (0.453,) * 3, ETAIN, ÉMAIL, 13, 7)


def aube(n, o, t, u, v, fil, verre):
    z = t + Y * 1.219
    if n == 16:
        for i in range(11):
            a = radial(i * tau / 11)
            o.courbe(
                [
                    t + a * 0.469,
                    t + a * 0.911 + Y * 0.721,
                    t + a * 0.397 + Y * 1.642,
                    t + a * 0.96 + Y * 2.221,
                ],
                (0.083, 0.119, 0.099, 0.156),
                LAIT if i % 2 else JADE,
                ÉMAIL,
                6,
            )
        o.fut(t + Y * 1.743, t + Y * 2.269, 0.211, 0.134, fil, LAITON, 9)
        o.boule(z + Y * 0.798, (0.493, 0.541, 0.498), verre, LAMPE, 12, 6)
    if n == 17:
        for i in (-1, 1):
            centre = z + u * 0.427 * i + Y * 0.413 * i
            o.poutre(t + u * 0.427 * i, centre, 0.057, fil, LAITON)
            for j in range(12):
                a = tau * j / 12.0
                f = u * cos(a) + Y * sin(a)
                o.poutre(centre, centre + f * (0.592 + 0.074 * (j % 2)), 0.046, fil, LAITON)
            o.boule(centre, (0.382,) * 3, verre if i == 1 else JADE, LAMPE, 13, 7)
    if n == 18:
        for axis in (Y, v, (v + Y).normalized()):
            anneau(o, z, u, axis, 0.922, 0.061, fil, LAITON, 26)
        disque(o, z, v, 0.174, 0.322, OR, LAITON, 12)
        for s in (-1, 1):
            o.fut(z, z + (u * 0.822 + Y * 0.369) * s, 0.244, 0.017, ROUGE if s == 1 else PERLE, ÉMAIL, 7)
            o.poutre(t + u * 0.676 * s, z + u * 0.676 * s, 0.087, fil, FER)
    if n == 19:
        for j in range(3):
            p = t + Y * (0.216 + j * 0.661)
            disque(o, p, Y, 0.829, 0.111, fil, GRÈS, 8)
            for i in range(7):
                a = radial(i * tau / 7 + j * 0.374)
                t0 = p + a * 0.633 + Y * 0.182
                o.boule(t0, (0.156, 0.162, 0.148), (JADE, PERLE, LAIT, verre)[(i + j) % 4], ÉMAIL, 8, 4)
        o.fut(t, t + Y * 2.211, 0.148, 0.115, OR, LAITON, 9)
        o.fut(t + Y * 2.091, t + Y * 2.498, 0.922, 0.054, ROUGE, ÉMAIL, 11)
    if n == 20:
        for i in range(3):
            f = radial(i * pi / 3)
            anneau(o, z, f, Y, 1.022, 0.067, fil, LAITON, 24)
        for i in range(8):
            a = radial(i * pi / 4)
            o.boule(z + a * 0.943, (0.148,) * 3, verre, LAMPE, 9, 4)
        disque(o, t + Y * 0.144, Y, 0.443, 0.295, OR, LAITON, 10)
        o.boule(z, (0.577,) * 3, PERLE, ÉMAIL, 16, 9)


def decoration(g):
    """Les cartes restent libres de tout obstacle, y compris devant les objets des salles."""
    n = g.n
    x, z, a = g.b["ecrin"]
    u = radial(a)
    v = u.cross(Y)
    t = point(x, 0, z)
    o = g.lot("Cabinet")
    c = g.c
    o.fut(t, t + Y * 0.792, 1.267, 0.973, ENCRE, GRÈS, 16)
    c.fut(t, t + Y * 2.83, 1.279, 1.125, BLEU, FER, 12)
    for h, r, e, ton in (
        (0.126, 1.315, 0.138, g.metal),
        (0.539, 1.153, 0.071, OR),
        (0.837, 1.184, 0.121, g.pierre),
        (0.931, 1.071, 0.074, g.metal),
    ):
        disque(o, t + Y * h, Y, r, e, ton, GRÈS, 16)
    for j in range(8):
        r = radial(j * pi / 4)
        disque(o, t + r * 1.169 + Y * 0.347, r, 0.119, 0.184, g.lueur, LAMPE, 7)
    (greve, lagune, nuit, aube)[g.style](n, o, t + Y * 0.967, u, v, g.metal, g.lueur)
    g.feu(t + v * 1.657 + Y * 2.742, g.lueur, 7.829, 2.139)
    # La salle se reconnaît de l'autre côté du passage par sa couronne en mosaïque.
    centre = q(g.d["stations"][1][1:3])
    nb = 7 + (n % 6)
    for i in range(nb):
        f = radial(i * tau / nb - 0.174 * n)
        r = f.cross(Y)
        p = centre + Y * 0.012
        dalle(
            o,
            [p + f * 0.542, p + f * 1.342 + r * 0.333, p + f * 2.218, p + f * 1.342 - r * 0.333],
            g.metal,
            LAITON,
        )
        dalle(
            o,
            [
                p + f * 1.067 + Y * 0.007,
                p + f * 1.409 + r * 0.165 + Y * 0.007,
                p + f * 1.868 + Y * 0.007,
                p + f * 1.409 - r * 0.165 + Y * 0.007,
            ],
            BLEU if i % 2 else JADE,
            ÉMAIL,
        )
        z = centre + Y * (g.h - 0.044)
        d = f * 2.016
        e = radial((i + 1) * tau / nb - 0.174 * n) * 2.016
        o.poutre(z + d, z + e, 0.082, g.metal, LAITON)
        o.poutre(z + d, z - Y * 0.517, 0.048, g.metal, LAITON)
        disque(o, z + d - Y * 0.163, Y, 0.123, 0.336, g.lueur, LAMPE, 8)
    o.boule(centre + Y * (g.h - 0.456), (0.426, 0.359, 0.414), g.lueur, LAMPE, 11, 6)
    g.feu(centre + Y * 3.622, g.lueur, 8.781, 2.222)
    # Les bouts de branche se distinguent des boucles rejoignant le chemin.
    for i, ligne in enumerate(g.d["annexes"]):
        if ligne[-1] in g.d["axe"]:
            continue
        fin = q(ligne[-1])
        direction = (fin - q(ligne[-2])).normalized()
        p = fin + Y * (g.h - 0.284)
        for s in (-1, 1):
            o.poutre(p + s * direction * 0.97 + Y * 0.356, p - Y * 0.613, 0.077, g.metal, LAITON)
        conque(o, p - Y * 0.682, Y.cross(-direction), Y, 0.583, g.metal, JADE, g.lueur, 6 + i)
        g.feu(fin + Y * 2.892, g.lueur, 6.615, 1.438)
