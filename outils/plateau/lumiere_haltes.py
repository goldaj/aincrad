"""Silhouettes des repos du 001. Chaque montage se fixe à la charpente à 4,21 m."""

from math import cos, sin, pi, tau
from random import Random

from dais import attache, cloche, feston, tulipe
from ensembles_blender import anneau, radial
from maillage import X, Y, Z, FER, LAITON, ÉMAIL, LAMPE, BOIS, ÉTOFFE, TRONC, LIMBE, PETALE

PLAFOND = 4.208


def maree(g, t, n):
    o, metal = g.decor, g.metal
    if n == 2:
        # Deux membrures d'une coque portant des lanternes de pêche.
        for s in (-1, 1):
            points = []
            for j in range(25):
                a = (j - 12) / 12
                q = t + X * (3.624 * a) + Z * (s * (1.243 - 0.984 * a * a)) + Y * (3.171 + 0.61 * a * a)
                points.append(q)
                if j in (0, 12, 24):
                    attache(o, q, PLAFOND, metal, r=0.035)
                if j % 4 == 0:
                    tulipe(o, q - Y * 0.335, g.col, metal, k=0.888)
            o.courbe(points, 0.074, "674539", BOIS, n=8)
            o.courbe([p + Y * 0.055 for p in points], 0.033, metal, LAITON, n=6)
        for j in range(7):
            a = (j - 3) / 3
            q = t + X * (3.624 * a) + Y * (3.171 + 0.61 * a * a)
            anneau(
                o,
                q,
                Z,
                Y,
                1.243 - 0.984 * a * a,
                0.036,
                metal,
                LAITON,
                16,
                depart=pi,
                fin=tau,
                rayon_v=0.382 - 0.211 * a * a,
            )
        return
    # Une conduite à degrés sur trois potences déverse des fils de lumière.
    a = t + Y * 3.746
    for s in (-1, 1):
        q = a + Z * s * 1.537
        o.fut(q - X * 3.033, q + X * 3.033, 0.125, 0.125, "4a817e", ÉMAIL, n=12)
        for j in range(7):
            p = q + X * (j - 3) * 0.959
            o.fut(p - X * 0.068, p + X * 0.068, 0.164, 0.164, metal, LAITON, n=10)
            if j in (0, 3, 6):
                attache(o, p, PLAFOND, metal, r=0.044)
            d = p - Y * (0.53 + 0.104 * ((j + 3 * s) % 4))
            o.fut(p - Y * 0.097, d, 0.047, 0.015, "67c5dc", LAMPE, n=6)
            o.boule(d, (0.072, 0.124, 0.072), g.col, LAMPE, n=8)
    for x in (-2.879, 0.0, 2.879):
        q = a + X * x
        o.fut(q - Z * 1.611, q + Z * 1.611, 0.123, 0.123, metal, LAITON, 10)
        anneau(o, q - Y * 0.209, Z, Y, 0.684, 0.053, "278789", ÉMAIL, 17, depart=pi, fin=tau)


def musique(g, t, n):
    o, metal = g.decor, g.metal
    if n == 3:
        # Deux plats suspendus par trois chaînes. Laiton ajouré, cœur orangé.
        for s in (-1, 1):
            q = t + X * s * 2.081 + Y * 2.932
            o.fut(q - Y * 0.228, q, 0.186, 0.811, "472a34", FER, n=16)
            o.fut(q - Y * 0.039, q + Y * 0.154, 0.807, 0.843, "ac491d", ÉMAIL, n=16)
            o.fut(q + Y * 0.137, q + Y * 0.209, 0.754, 0.684, "ee742e", LAMPE, n=16)
            for h in (0.0, 0.19):
                anneau(o, q + Y * h, X, Z, 0.849, 0.036, metal, LAITON, 24)
            for j in range(12):
                u = radial(j * tau / 12)
                p = q + u * 0.843
                o.fut(p - Y * 0.027, p + Y * 0.243, 0.047, 0.033, metal, LAITON, 6)
                if j % 4 == 0:
                    attache(o, p + Y * 0.228, PLAFOND, metal, r=0.023)
                    for k in range(6):
                        anneau(
                            o,
                            p + Y * (0.293 + k * 0.125),
                            u if k % 2 else Y.cross(u),
                            Y,
                            0.051,
                            0.014,
                            "b17945",
                            LAITON,
                            8,
                            rayon_v=0.089,
                        )
                a = q + u * (0.387 + j % 2 * 0.173) + Y * 0.17
                o.fut(
                    a,
                    a + Y * (0.221 + 0.117 * (j % 3)) + u * 0.077,
                    0.147,
                    0.009,
                    "ffaf55" if j % 3 else "ff753e",
                    LAMPE,
                    n=6,
                )
        return
    if n == 7:
        # Deux portiques croisés. Tubes ouverts à leurs deux extrémités.
        for i in range(2):
            u, v = (X, Z) if i == 0 else (Z, X)
            c = t + Y * (3.877 + i * 0.091)
            o.poutre(c - u * 3.86, c + u * 3.86, 0.163, "56352e", BOIS, 0.242)
            for s in (-1, 1):
                q = c + u * 3.577 * s
                attache(o, q, PLAFOND, metal, r=0.047)
                for j in range(6):
                    a = q - s * u * (0.332 + j * 0.213)
                    b = a - Y * (0.538 + 0.413 * cos(j * 0.743 + i))
                    o.fut(a, b, 0.077, 0.086, metal, LAITON, 12, cap=False)
                    o.fut(b, b + Y * 0.061, 0.098, 0.097, g.col, LAMPE, 10, cap=False)
                q = c + s * u * 1.584
                o.fut(q, q - Y * 0.287, 0.039, 0.043, metal, LAITON, 8)
                cloche(o, q - Y * 0.966, 0.394, "be783e", metal)
        p = t + Y * 2.813
        cloche(o, p, 0.566, "ca8d4a", metal)
        o.fut(p + Y * 0.981, p + Y * 1.208, 0.067, 0.068, metal, LAITON, 8)
        return
    # Lampions en hélice, lacets en laque et côtes de bois.
    for j in range(12):
        a = j * tau / 12
        q = t + radial(a) * (1.643 + 0.604 * cos(3 * a)) + Y * (3.271 + 0.212 * sin(3 * a + 0.344))
        attache(o, q + Y * 0.244, PLAFOND, metal)
        k = 1.04 - 0.227 * (j % 2)
        teinte = ("faa647", "fdd77c", "ea6e2b")[j % 3]
        o.boule(q, (0.227 * k, 0.314 * k, 0.227 * k), teinte, LAMPE, n=10, etages=6)
        for s in (-1, 1):
            p = q + Y * (s * 0.244 * k)
            o.fut(p, p + s * Y * 0.111, 0.154 * k, 0.108 * k, "762f26", BOIS, 10)
            anneau(o, q + Y * (s * 0.114 * k), X, Z, 0.218 * k, 0.012, "b04724", LAITON, 10)
        o.fut(q - Y * 0.327 * k, q - Y * 0.461 * k, 0.013, 0.043, "ba3527", ÉTOFFE, n=6)
    q = t + Y * 3.562
    for i in range(3):
        anneau(o, q, radial(i * pi / 3), Y, 0.608, 0.024, metal, LAITON, 24)
    tulipe(o, t + Y * 2.923, g.col, metal, k=1.91)
    attache(o, q + Y * 0.115, PLAFOND, metal, r=0.028)


def fleurs(g, t, n):
    # Le bois vivant reprend les joints de la galerie. La graine locale ne
    # change ni la répartition des salles ni les éclairages de passage.
    o, metal = g.decor, g.metal
    r = Random(6208 + n * 1187)
    if n == 12:
        for i in range(-2, 3):
            for j in range(-1, 2):
                if abs(j + i) > 2:
                    continue
                q = t + X * 0.938 * (i + j * 0.5) + Z * 0.812 * j + Y * r.uniform(2.952, 3.519)
                h = r.uniform(0.214, 0.419)
                teinte = r.choice(("f0ad37", "fdb54e", "d38421", "ffdf69"))
                o.fut(q, q + Y * h, 0.482, 0.49, teinte, ÉMAIL, 6)
                o.fut(q - Y * 0.061, q + Y * 0.006, 0.407, 0.418, teinte, LAMPE, 6)
                for k in (0, h):
                    anneau(o, q + Y * k, X, Z, 0.49, 0.038, metal, LAITON, 6)
                attache(o, q + Y * h, PLAFOND, metal, r=0.022)
                o.boule(q - Y * 0.12, (0.083, 0.174, 0.083), g.col, LAMPE, n=7)
        return
    tons = ("367360", "79ab55", "4c8541", "9cc164") if n == 4 else ("662648", "461f46", "ae3246", "ed644d")
    tiges = ("623c2b", "493023") if n == 4 else ("502433", "6c2538")
    # Une souche dans la clef ou un berceau d'épines qui monte des traverses.
    o.fut(t + Y * 3.746, t + Y * 4.214, 0.177, 0.339, tiges[0], TRONC, 10)
    for i in range(7 if n == 4 else 6):
        a = i * tau / (7 if n == 4 else 6) + 0.121
        u, v = radial(a), radial(a + pi / 2)
        bout = min(5.42 / max(0.015, abs(u.x)), 4.36 / max(0.015, abs(u.z)))
        pts = []
        for j in range(13):
            f = j / 12
            a1 = sin(pi * f)
            q = (
                t
                + u * (bout * f)
                + Y * (3.92 - a1 * (0.412 + 0.26 * (i % 2)))
                + v * (0.293 * sin(0.56 * j + i) * a1)
            )
            pts.append(q)
            if j < 2 or j > 10:
                continue
            s = (-1) ** j
            tige = (
                q + v * r.uniform(0.213, 0.752) * s + u * r.uniform(-0.234, 0.531) - Y * r.uniform(0.069, 0.298)
            )
            o.fut(q, tige, 0.051, 0.019, tiges[1], TRONC, n=5)
            if n == 15:
                o.fut(q, tige - Y * 0.344, 0.083, 0.002, "bb5669", TRONC, n=6)
                o.fut(tige, tige + v * s * 0.35, 0.055, 0.003, "c97d60", LAITON, n=6)
            for k in range(4):
                d = radial(a + k * 1.562 + r.uniform(-0.64, 0.27))
                l = Y.cross(d)
                centre = tige + d * r.uniform(0.164, 0.281) - Y * r.uniform(0.017, 0.193)
                cible = centre + d * 0.161 - Y * 0.043
                for c in (-1, 1):
                    # Garder la nervure en arête commune. Un quad concave
                    # pouvait être recoupé sur l'autre diagonale à l'export.
                    cote, pli, ton = centre + l * c * 0.119, centre + Y * 0.051, r.choice(tons)
                    o.face([tige, cote, pli][::c], ton, LIMBE)
                    o.face([pli, cote, cible][::c], ton, LIMBE)
            if j % 3 == 1:
                b = tige - Y * 0.131
                o.fut(tige, b, 0.019, 0.016, metal, LAITON, 5)
                for k in range(5):
                    d = radial(k * tau / 5)
                    a2 = Y.cross(d)
                    c = b + d * 0.133
                    o.face(
                        [b, c + a2 * 0.098, c + d * 0.099 + Y * 0.078, c - a2 * 0.098],
                        r.choice(("f3dbd2", "8ca6c8", "ebc3cf") if n == 4 else ("ae3156", "f27483", "ab3951")),
                        PETALE,
                    )
                o.boule(b, (0.071, 0.12, 0.071), g.col, LAMPE, 6, 3)
        o.courbe(pts, [0.131 - 0.0052 * j + 0.024 * cos(j * 2.7) for j in range(13)], tiges[i % 2], TRONC, n=8)
        if i % 2 == 1:
            o.courbe(
                [p + Y * 0.078 + v * 0.112 * sin(k * 2.067) for k, p in enumerate(pts)],
                0.057,
                tiges[1],
                TRONC,
                n=5,
            )


def glaces(g, t, n):
    o, metal = g.decor, g.metal
    if n == 5:
        # Deux rangs de miroirs biseautés, les chants se voient depuis la galerie.
        for s in (-1, 1):
            for j in range(9):
                a = j * pi / 8
                u, v = radial(a), radial(a + pi / 2)
                q = t + u * (2.488 if s > 0 else -2.046) + Y * (3.248 + 0.145 * cos(a * 3 + 0.4))
                p = q + Y * 0.488
                attache(o, p, PLAFOND, metal)
                for axe in (u, v):
                    l = 0.18 if axe == u else 0.312
                    a0, b0 = q + axe * l, q - axe * l
                    d = q - Y * 0.493
                    o.face([p, a0, d, b0], "7ca4bc", ÉMAIL)
                    # Chaque profil s'arrête à la pointe. Une tangente de
                    # retour ne définit pas la normale d'un fil continu.
                    for coin in (a0, b0):
                        for pointe in (p, d):
                            o.fut(coin, pointe, 0.024, 0.017, metal, LAITON, n=6, cap=False)
                o.boule(q, (0.067, 0.126, 0.069), g.col, LAMPE, n=7)
        return
    if n == 16:
        for i in range(6):
            u, v = radial(i * pi / 3), radial(i * pi / 3 + pi / 2)
            a = t + Y * 3.061
            b = a + u * 3.317 + Y * 0.91
            o.fut(a, b, 0.129, 0.054, "87bed9", ÉMAIL, 7)
            o.fut(b, b + Y * 0.267, 0.061, 0.092, metal, LAITON, 8)
            for k in range(4):
                q = a.lerp(b, (k + 1) / 6)
                for s in (-1, 1):
                    p = q + u * 0.36 + v * (s * 0.413) + Y * 0.132
                    o.fut(q, p, 0.073, 0.043, metal, LAITON, 6)
                    o.fut(p, p - Y * (0.288 + k * 0.088), 0.095, 0.005, g.col, LAMPE if k == 1 else ÉMAIL, 6)
        o.boule(t + Y * 3.062, (0.289, 0.298, 0.289), g.col, LAMPE, n=10)
        return
    anneau(o, t + Y * 3.892, X, Z, 1.874, 0.101, metal, LAITON, 32)
    for i in range(15):
        u = radial(i * tau / 15)
        q = t + u * 1.874 + Y * 3.893
        if not i % 3:
            attache(o, q, PLAFOND, metal, r=0.043)
        p = q - u * 0.367 - Y * (0.923 + 0.323 * sin(2.994 * i))
        a = p.lerp(q, 0.438) + u * 0.141
        o.fut(p, a, 0.018, 0.193, g.col if i % 2 else "8d6eb9", ÉMAIL, 6)
        o.fut(a, q, 0.193, 0.112, "74529c", ÉMAIL, 6, cap=False)
        o.fut(p + Y * 0.027, a + u * 0.183, 0.007, 0.033, "d9b8ff", LAMPE, 5)
    o.fut(t + Y * 2.748, t + Y * 3.882, 0.019, 0.261, g.col, LAMPE, 7)
    o.fut(t + Y * 3.771, t + Y * 4.218, 0.278, 0.303, "68358d", ÉMAIL, 7)


def astronomie(g, t, n):
    o, metal = g.decor, g.metal
    if n == 6:
        # Cercle de l'équateur, deux orbites et bras excentrés.
        q = t + Y * 3.332
        o.boule(q, (0.362, 0.362, 0.362), "ffbc57", LAMPE, n=14, etages=7)
        o.fut(q + Y * 0.114, q + Y * 0.869, 0.073, 0.106, metal, LAITON, 10)
        for i in range(3):
            a = i * tau / 3 + 0.179
            u, v = radial(a), radial(a + pi / 2)
            v = (v + Y * (0.348 - 0.266 * i)).normalized()
            r = 0.951 + i * 0.528
            anneau(o, q, u, v, r, 0.041, metal if i != 1 else "b67539", LAITON, 36)
            b = q + u * r
            o.boule(b, (0.194, 0.194, 0.194), ("389ca4", "c4673b", "4c7ca9")[i], ÉMAIL, n=10, etages=6)
            anneau(o, b, X, Y, 0.244, 0.019, g.col, LAMPE, 18)
            for s in (-1, 1):
                c = q + v * r * s
                attache(o, c, PLAFOND, metal, r=0.017)
                o.boule(c, (0.064, 0.064, 0.064), g.col, LAMPE, n=7)
        anneau(o, q, X, Y, 0.613, 0.032, metal, LAITON, 24)
        return
    if n == 13:
        # Pendule court suspendu au milieu de deux crémaillères.
        for s in (-1, 1):
            q = t + Y * 3.485 + Z * 1.434 * s
            o.poutre(q - X * 3.036, q + X * 3.036, 0.143, "744739", BOIS, 0.268)
            o.poutre(q - X * 3.026 - Y * 0.081, q + X * 3.026 - Y * 0.081, 0.027, metal, LAITON, 0.141)
            for k in (-1, 1):
                attache(o, q + X * 2.761 * k, PLAFOND, metal, r=0.053)
            for k in range(19):
                a = (k - 9) * 0.309
                r = 0.154 + 0.069 * cos(k * 0.747)
                p = q + X * a
                o.bloc(p - Y * r, (0.102, 2 * r, 0.114), metal, LAITON)
                o.bloc(p - Y * (2 * r), (0.118, 0.065, 0.132), g.col, LAMPE)
        q = t + Y * 3.502
        o.fut(q - Z * 1.857, q + Z * 1.857, 0.086, 0.093, metal, LAITON, 10)
        for s in (-1, 1):
            p = q + Z * s * 1.693
            anneau(o, p, X, Y, 0.652, 0.047, metal, LAITON, 24)
            for j in range(8):
                r = X * cos(j * pi / 4) + Y * sin(j * pi / 4)
                o.poutre(p, p + r * 0.656, 0.036, "697583", FER)
            o.fut(p, p + s * Z * 0.138, 0.135, 0.137, g.col, LAMPE, 10)
        a = q + X * 0.336 - Y * 0.493
        o.poutre(q, a, 0.071, metal, LAITON)
        o.boule(a, (0.273, 0.273, 0.142), metal, LAITON, n=12, etages=6)
        o.fut(a - Z * 0.143, a + Z * 0.143, 0.138, 0.138, g.col, LAMPE, 12)
        return
    # Ombre de la lune légèrement décalée, double couronne oblique.
    p = t + Y * 3.269
    disque = Z * 0.239 + Y
    disque.normalize()
    u = X
    v = disque.cross(u)
    o.fut(p - disque * 0.074, p + disque * 0.066, 0.981, 0.981, "19182c", ÉMAIL, n=40)
    anneau(o, p + u * 0.181, u, v, 1.087, 0.076, "fcd89b", LAMPE, 40)
    for i, r in enumerate((1.373, 1.977)):
        anneau(o, p, u, v, r, 0.036, metal, LAITON, 36)
        for j in range(9):
            b = p + (u * cos(j * tau / 9) + v * sin(j * tau / 9)) * r
            if j % 3 == 0:
                attache(o, b, PLAFOND, metal, r=0.028)
            o.boule(b, (0.113, 0.113, 0.113), g.col if i else "826665", LAMPE if i else ÉMAIL, 8, 4)
    for i in range(18):
        w = u * cos(i * tau / 18) + v * sin(i * tau / 18)
        o.fut(p + w * 0.923, p + w * (1.482 + 0.463 * (i % 2)), 0.054, 0.006, metal, LAITON, 5)


def tenture(g, t, n):
    o, metal = g.decor, g.metal
    if n == 10:
        for i in range(-1, 2):
            q = t + Z * i * 2.868 + Y * 3.841
            o.poutre(q - X * 3.991, q + X * 3.991, 0.088, metal, LAITON)
            for s in (-1, 1):
                p = q + X * s * 3.953
                attache(o, p, PLAFOND, metal, r=0.029)
                feston(o, p, q, 0.503, "2f4868" if i == 0 else "912735", metal, frange=0.454, ondes=5, motifs=7)
            attache(o, q, PLAFOND, metal, r=0.031)
            tulipe(o, q - Y * 0.589, g.col, metal, k=1.41)
        return
    q = t + Y * 3.711
    for i in range(10):
        u = radial(tau * i / 10)
        p = q + u * 3.537 + Y * 0.151
        attache(o, p, PLAFOND, metal, r=0.024)
        feston(
            o,
            p,
            q,
            0.472,
            ("9c3750", "cf653e", "713754", "834052", "d47032")[i % 5],
            metal,
            frange=0.374,
            ondes=3,
            motifs=4,
        )
    o.boule(q - Y * 0.389, (0.573, 0.588, 0.573), "ffac53", LAMPE, n=17, etages=10)
    anneau(o, q - Y * 0.501, X, Z, 0.661, 0.043, metal, LAITON, 28)
    attache(o, q, PLAFOND, metal, r=0.112)


def bibliotheque(g, t, n):
    # Quatre rails de lecture sur deux berceaux. Les folios se voient par en dessous.
    o, metal = g.decor, g.metal
    for s in (-1, 1):
        p = t + X * s * 2.536 + Y * 3.499
        for j in (-1, 1):
            q = p + X * j * 0.348
            o.poutre(q - Z * 3.43, q + Z * 3.43, 0.123, "503039", BOIS, 0.152)
            for k in (-1, 1):
                a = q + Z * 2.847 * k
                attache(o, a, PLAFOND, metal, r=0.032)
                tulipe(o, a - Y * 0.539, g.col, metal, k=1.29)
        for i in range(7):
            q = p + Z * 0.717 * (i - 3)
            for j in (-1, 1):
                a = q + Z * 0.231 * j
                o.fut(a - X * 0.513, a + X * 0.513, 0.097, 0.097, "d8b27f", ÉMAIL, n=12)
                for k in (-1, 1):
                    b = a + X * 0.478 * k
                    o.fut(b, b + X * k * 0.123, 0.118, 0.074, metal, LAITON, n=8)
            feston(
                o,
                q - Z * 0.232,
                q + Z * 0.232,
                0.18,
                ("7f2a28", "3f5b92", "9f7742")[i % 3],
                metal,
                frange=0.124,
                motifs=1,
                ondes=1,
            )
    o.poutre(t + Y * 3.572 - X * 3.53, t + Y * 3.572 + X * 3.53, 0.152, "633830", BOIS)
    for j in (-1, 0, 1):
        p = t + X * (j * 1.193) + Y * 2.817
        tulipe(o, p, g.col, metal, k=1.696)
        attache(o, p + Y * 0.677, PLAFOND, metal, r=0.039)


def porcelaine(g, t, n):
    # Chapelet de porcelaines creuses et clochettes d'étain.
    o, metal = g.decor, g.metal
    for j in range(9):
        a = j * tau / 9
        q = t + Y * (2.94 + 0.299 * (j % 2)) + radial(a) * 2.045
        attache(o, q + Y * 0.592, PLAFOND, metal)
        profil = (
            (0.0, 0.079),
            (0.102, 0.156),
            (0.233, 0.214),
            (0.34, 0.223),
            (0.471, 0.142),
            (0.503, 0.084),
            (0.599, 0.127),
        )
        for i, ((h, x), (k, r)) in enumerate(zip(profil, profil[1:])):
            ton = ("416ca1", "f1e7d6", "5071a2", "f6ecda", "4d6c9e", "bfcace")[i]
            o.fut(q + Y * h, q + Y * k, x, r, ton, ÉMAIL, 12, cap=False)
        for h, x in (profil[0], profil[2], profil[-1]):
            anneau(o, q + Y * h, X, Z, x, 0.014, metal, LAITON, 12)
        cloche(o, q - Y * 0.198, 0.114, "7892a7", metal)
        o.boule(q - Y * 0.235, (0.046, 0.089, 0.046), g.col, LAMPE, n=7)
    for k in (-1, 0, 1):
        p = t + X * k * 0.774 + Y * (2.739 + 0.267 * abs(k))
        tulipe(o, p, "bedeea", metal, k=1.614)
        attache(o, p + Y * 0.667, PLAFOND, metal)


MONTAGES = {
    2: maree,
    3: musique,
    4: fleurs,
    5: glaces,
    6: astronomie,
    7: musique,
    8: glaces,
    9: maree,
    10: tenture,
    11: bibliotheque,
    12: fleurs,
    13: astronomie,
    14: porcelaine,
    15: fleurs,
    16: glaces,
    17: musique,
    18: tenture,
    19: astronomie,
}


def suspendre(g, t):
    n = g.p.n
    depart = len(g.decor.sommets)
    MONTAGES[n](g, t, n)
    # Repère du maillage dans Blender. La troisième coordonnée est l'altitude.
    pts = g.decor.sommets[depart:]
    if not pts or min(p[2] for p in pts) < 2.56 or not 4.0 <= max(p[2] for p in pts) <= 4.244:
        raise ValueError(f"{g.p.id} · vérifier garde au sol et fixation en voûte")
