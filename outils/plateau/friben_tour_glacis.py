"""Les terrasses de craie dans les 85 mètres réservés à la tour du nord."""

from math import cos, sin, pi, tau
from random import Random
from fabrique_blender import (
    melange,
    X,
    Y,
    Z,
    radial as d,
    anneau,
    equerre,
    disque,
    cintre,
    corolle,
    GRÈS,
    FER,
    LAITON,
    ÉMAIL,
    LAMPE,
    ROC,
)
from granit_blender import cap
from tours_blender import dalle
from nacres_parures import ENCRE, BLEU, JADE, OR, LAIT, PERLE, ROUGE, ETAIN, TUILE, conque, feuille

DALLES = "nord_glacis"
BANK = "nord_fossiles"
FLEURS = "nord_lin"
APPUIS = [BANK]
CRAIE = "dbd7c6"


def fossiles(g):
    r = Random(7081)
    for k in range(3):
        o = g.lot(BANK, f"Roche{k}", modele=True)
        c = g.contact(BANK, f"Roche{k}")
        for i in range(3):
            t = X * (i - 1) * 1.311 + Z * 0.418 * (i % 2)
            h = (3.443, 5.163, 7.147)[k] * r.uniform(0.611, 1.076)
            v = X * r.uniform(-0.478, 0.367)
            # La stratification sort par endroits de la masse. Chaque famille possède
            # une pente et une cassure propres, avec des joubarbes sur les ressauts.
            c.fut(t - Y * 0.473, t + v + Y * h, 1.391, 0.644, CRAIE, ROC, 7)
            e = Random(311 * i + 317 * k)
            anneaux = []
            for j, (niv, rayon) in enumerate(
                (
                    (-0.17, 1.51),
                    (0.24, 1.347),
                    (0.31, 1.429),
                    (0.619, 1.079),
                    (0.72, 1.083),
                    (0.912, 0.873),
                    (1.0, 0.49),
                )
            ):
                centre = t + Y * (h * niv) + v * niv
                pts = []
                for secteur in range(8):
                    a = secteur * pi * 0.25
                    pente = 0.32 * cos(a + i + k)
                    f = (
                        centre
                        + d(a) * rayon * e.uniform(0.883, 1.122)
                        + Y * (pente + e.uniform(-0.041, 0.035))
                    )
                    pts.append(f)
                if anneaux:
                    for m, (x, z) in enumerate(zip(pts, pts[1:] + pts[:1])):
                        ton = ("c8c3b4", CRAIE, "b6b5aa", LAIT, "c4c0ac", CRAIE, LAIT)[j]
                        teinte = melange(ton, e.uniform(0.849, 1.117))
                        o.face([anneaux[-1][m], x, z, anneaux[-1][(m + 1) % 8]], teinte, ROC)
                anneaux.append(pts)
            dalle(o, pts, LAIT, ROC)
            for m in range(1 + k):
                q = anneaux[2 + m][(m * 5 + 2) % 8]
                o.boule(q, (0.344, 0.141, 0.434), "859250", ROC, 6, 3)
                for n in range(5):
                    w = d(n * 2.39 + i)
                    feuille(o, q, w.cross(Y), w * 0.65 + Y * 0.531, 0.457, "749641" if n % 2 else "556947")
        g.ajouter(BANK, o, c)
        o = g.lot(FLEURS, f"Lin{k}", modele=True)
        for i in range(7):
            t = d(i * 2.39) * r.uniform(0.2, 0.843)
            o.boule(t, (0.32, 0.19, 0.288), CRAIE, ROC, 6, 3)
            for j in range(6):
                b = d(j * 2.448)
                feuille(
                    o,
                    t,
                    b.cross(Y),
                    b * 0.61 + Y * r.uniform(0.471, 0.948),
                    0.629,
                    ("669457", "528149", "8caa5d")[j % 3],
                )
            if i % 2 == 1:
                a = t + Y * r.uniform(0.546, 0.911)
                o.poutre(t, a, 0.026, "719347", FER)
                corolle(o, a, X, Z, 0.149, (PERLE, ROUGE, LAIT)[k], nb=7)
        g.ajouter(FLEURS, o)
    # Trois fossiles alignés le long de la chaussée. Les côtes de l'anneau sont en relief.
    o = g.lot(BANK, "Nautile", modele=True)
    c = g.contact(BANK, "Nautile")
    for lot in o, c:
        lot.fut(-Y * 0.216, Y * 0.749, 1.812, 1.551, CRAIE, GRÈS, 12)
        disque(lot, Y * 1.918, Z, 1.437, 0.534, ENCRE, ROC, 19)
    for s in (-1, 1):
        centre = Y * 1.918 + Z * 0.288 * s
        pts = []
        rayons = []
        for j in range(56):
            a = s * j * 0.278
            rayon = 0.118 + j * 0.0182
            t = centre + (X * cos(a) + Y * sin(a)) * rayon
            pts.append(t)
            rayons.append(0.046 + 0.00369 * j)
            if j % 2 == 0:
                v = X * cos(a) + Y * sin(a)
                o.poutre(t - v * 0.131 + Z * 0.197 * s, t + v * 0.211 + Z * 0.197 * s, 0.049, OR, LAITON)
        o.courbe(pts, rayons, PERLE, ÉMAIL, 7)
        anneau(o, centre, X, Y, 1.333, 0.071, OR, LAITON, 25)
    g.ajouter(BANK, o, c)


def rive(o, c, g, p, a):
    # Le belvédère d'angle traverse la galerie de roches. La coupe reste en retrait de l'allée.
    v = d(a)
    u = Y.cross(v)
    pied = p + v * 69.12
    for s in (-1, 1):
        t = pied + u * 3.661 * s
        for lot in (c, o):
            lot.fut(t - Y * 0.322, t + Y * 4.426, 0.756, 0.571, LAIT, GRÈS, 9)
        for h in (0.291, 1.062, 3.911, 4.223):
            disque(o, t + Y * h, Y, 0.869, 0.208, OR if h > 2.0 else JADE, LAITON, 10)
        conque(o, t + Y * 2.08 - u * 0.677 * s, v * s, Y, 0.63, OR, BLEU, PERLE)
    z = pied + Y * 4.326
    cintre(o, z, u, v, 3.521, 2.77, 0.714, 0.914, CRAIE, GRÈS, 17, claveaux=True, cle=0.248)
    anneau(o, z - v * 0.476, u, Y, 3.744, 0.069, OR, LAITON, 19, fin=pi, rayon_v=3.032)
    q = p + v * 79.52
    for lot in (o, c):
        lot.fut(q, q + Y * 0.923, 2.148, 2.481, ETAIN, GRÈS, 18)
    disque(o, q + Y * 0.951, Y, 2.35, 0.067, JADE, ÉMAIL, 18)
    anneau(o, q + Y * 1.023, X, Z, 2.407, 0.161, OR, LAITON, 23)
    for i in range(11):
        b = d(i * tau / 11.0)
        feuille(o, q + Y * 1.034, b.cross(Y), b + Y * 0.586, 1.672, PERLE if i % 2 else BLEU)
    o.boule(q + Y * 2.194, (0.757, 0.812, 0.78), PERLE, LAMPE, 12, 6)
    g.eclairer(q - v * 1.316 + Y * 2.667, PERLE, 8.243, 2.341)
    g.eclairer(z - v * 0.867, PERLE, 9.332, 2.543)


def construire(g, p):
    fossiles(g)
    o = g.lot(DALLES, "LaGreve")
    c = g.contact(DALLES, "LaGreve")
    # Chaussée de huit mètres, anneau et branches de trois mètres.
    for i in range(112):
        a, b = d(i * tau / 112), d((i + 1) * tau / 112)
        for z, r, h in ((57.748, 58.112, 0.033), (58.154, 61.78, 0.024), (61.821, 62.119, 0.041)):
            t = p + Y * h
            dalle(
                o,
                [t + a * z, t + b * z, t + b * r, t + a * r],
                (CRAIE if i % 2 else LAIT) if h < 0.03 else TUILE,
                GRÈS,
            )
    for i in range(23):
        q = p + Z * (47.155 + i * 1.622) + Y * 0.012
        for s in (-1, 1):
            o.bloc(q + X * s * 3.716, (0.416, 0.077, 1.583), JADE if i % 2 else LAIT, GRÈS)
    for s in (-1, 1):
        for j, z in enumerate((53.46, 66.84, 76.72)):
            q = p + X * (8.216 + 1.733 * j) * s + Z * z
            g.pose(BANK, "Nautile", q, -s * 0.574, 1.0 + j * 0.097)
            for k in range(5):
                g.pose(FLEURS, f"Lin{k % 3}", q + d(k * tau / 5) * 2.192, k * 0.478, 0.83, 117)
    for a in (0.0, pi):
        rive(o, c, g, p, a)
        v = d(a)
        for k in range(10):
            t = p + v * (62.873 + 1.418 * k)
            o.bloc(t, (1.357, 0.067, 3.774), CRAIE if k % 2 else LAIT, GRÈS, equerre(v))
    r = Random(701417)
    for i in range(59):
        a = (i + 0.5) * tau / 59
        v = d(a)
        if abs(v.z) < 0.173 or (v.z > 0 and abs(v.x) < 0.263):
            continue
        q = p + v * r.uniform(68.147, 79.136)
        k = (i + i // 8) % 3
        g.pose(BANK, f"Roche{k}", q, cap(Y.cross(v)), r.uniform(0.849, 1.226))
        for j in range(3):
            z = p + v * r.uniform(64.263, 66.711) + Y.cross(v) * (j - 1) * 1.872
            g.pose(FLEURS, f"Lin{(i + j) % 3}", z, i * 0.894, r.uniform(0.79, 1.243), 118)
    g.ajouter(DALLES, o, c)
