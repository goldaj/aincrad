"""Les aiguilles de schiste et l'ossature calcaire de la plaine occidentale."""

from itertools import pairwise
from math import sin, cos, tau, pi
from random import Random
from fabrique_blender import (
    X,
    Y,
    Z,
    point as p,
    radial as d,
    anneau,
    disque,
    melange,
    feuille,
    corolle,
    ROC,
    GRÈS,
    TRONC,
    CUIVRE,
    LAITON,
    LAMPE,
    BOIS,
    ÉMAIL,
)
from lexio_tour_plan import prise, traverses

PITONS = "lexio_aiguilles"
HERBES = "lexio_landes"
OS = "lexio_cotes"
APPUIS = [PITONS, OS]
BRUN, GRIS, CLAIR, VERT = "784a34", "728296", "ceb587", "5a8445"
OR, GIVRE, LAIT, BLEU = "cf9343", "9cdde9", "eadabd", "2c5060"
ROCLES = ("5f6872", "675f57", "545e6e", "64564f", "616872", "725d53")
COTES = ("eee1c1", "d1b695", "bb9e7b", "cfbfab")
LIMBES = ("8ba144", "d1ad55", "689a64", "aac463", "dda755")


def sol(r, axe, s, distance):
    x, _, z = axe.rive(s, distance, portee=5.0)
    return p(x, r.hauteur(x, z), z)


def piton(g, n):
    nom = f"Schiste{n}"
    o = g.lot(PITONS, nom, "Chas de pierre", modele=True)
    c = g.contact(PITONS, nom)
    r = Random(70831 + n)
    ton = ROCLES[n]
    # Les joints de strates changent de hauteur et de direction d'un piton à l'autre.
    anneaux = []
    rayons = [8.0, 8.41, 6.7, 6.41, 5.75, 5.71, 4.6, 4.29, 3.8, 2.77, 0.68]
    hauteurs = [-9.0, 0.17, 5.71, 8.36, 9.23, 16.33, 18.43, 19.01, 28.6, 33.2, 38.67]
    flancs = 9
    for j, (rayon, h) in enumerate(zip(rayons, hauteurs)):
        centre = p(0.061 * h + sin(j * 0.37), h, 1.043 * sin(n + j * 0.376))
        points = []
        for i in range(flancs):
            a = tau * i / flancs + 0.019 * j
            t = rayon * (1.0 + 0.117 * sin(i * 2.176 + n))
            points.append(centre + d(a) * t + Y * (0.617 * sin(a + n) + 0.221 * cos(a * 3.0 + n)))
        anneaux.append(points)
    for j, (a, b) in enumerate(pairwise(anneaux)):
        m = CLAIR if j in (3, 6) else ton
        for i in range(flancs):
            u, v = a[i], a[(i + 1) % flancs]
            w, z = b[i], b[(i + 1) % flancs]
            couleur = melange(m, 0.873 + 0.077 * sin(n + i * 1.21) + 0.231 * j / len(anneaux))
            o.face([u, w, z], couleur, ROC)
            o.face([u, z, v], melange(couleur, r.uniform(0.81, 1.173)), ROC)
            c.face([u, w, z, v], couleur, ROC)
    o.face(anneaux[-1][::-1], CLAIR, ROC)
    c.face(anneaux[-1][::-1], CLAIR, ROC)
    for i in range(7):
        a = d(i * 2.397 + n)
        t = a * r.uniform(4.41, 6.13)
        h = r.uniform(3.21, 17.41)
        o.courbe(
            [t - Y * 5.0, t - Y * 1.991, t + Y * h * 0.72, t * 0.868 + Y * h + X * 0.41],
            [2.41, 2.72, 1.737, 0.124],
            r.choice(ROCLES),
            ROC,
            6,
        )
    for i in range(18):
        t = d(i * 2.397) * r.uniform(5.74, 7.63)
        o.boule(t, (1.721, r.uniform(1.69, 3.11), 1.417), r.choice(ROCLES), ROC, 6, 3, 0.19)
    g.ajouter(PITONS, o, c)


def arche(g, r, axe, s):
    """Le piton double se resserre au-dessus du sentier puis s'ouvre en amande."""
    cle = "lexio_chas"
    o = g.lot(cle, "LaGrandeAiguille")
    c = g.contact(cle, "LaGrandeAiguille")
    a = axe.angle(s, 4.0)
    v = d(a)
    u = v.cross(Y)
    t = sol(r, axe, s, 0.0)
    for cote in (-1, 1):
        org = t + u * 13.4 * cote
        haut = t + Y * 63.62 + u * 1.932
        socle = [
            org - Y * 7.7,
            org + Y * 5.7,
            org + Y * 10.4 - u * 4.618 * cote,
            t + Y * 14.622 + v * cote * 0.7,
        ]
        arc = [
            t + Y * 14.2,
            org + Y * 22.73 - u * 5.311 * cote,
            org + Y * 34.7 - u * 0.462 * cote,
            org + Y * 42.79 - u * 1.186 * cote,
            t + Y * 55.23 + u * 3.1 * cote,
            haut,
        ]
        for points, ep, ton in (
            (socle, [6.538, 4.52, 3.55, 3.72], ROCLES[2]),
            (arc, [3.631, 2.71, 4.13, 3.27, 3.81, 1.217], ROCLES[0]),
        ):
            o.courbe(points, ep, ton, ROC, 9)
            c.courbe(points, ep, ton, ROC, 8)
            for i in range(5):
                b = [
                    q + v * (h * 0.77 * sin(i * 2.37)) - u * (h * 0.685 * cote * cos(i * 2.37))
                    for q, h in zip(points, ep)
                ]
                o.courbe(b, [e * (0.39 if i % 2 else 0.27) for e in ep], ROCLES[(i + cote) % 6], ROC, 6)
        o.courbe(
            [arc[j] - v * 1.86 - u * cote * 1.972 for j in range(1, 5)],
            [0.34, 0.658, 0.71, 0.084],
            CLAIR,
            GRÈS,
            6,
        )
    for i in range(12):
        q = t + v * (sin(i) * 1.233) + u * (cos(i * 2.193) * 4.117) + Y * 13.0
        o.fut(q, q - Y * (3.52 + 1.092 * cos(i)), 0.584, 0.072, CLAIR if i % 3 else GIVRE, GRÈS, 6)
    g.ajouter(cle, o, c)


def vertebre(g, k):
    """Un tronçon de onze mètres. Tous les os sont des concrétions immobiles."""
    nom = f"Calcaire{k}"
    o = g.lot(OS, nom, "Os du dragon", modele=True)
    c = g.contact(OS, nom)
    r = Random(71811 + k)
    ton = COTES[k % 4]
    # Les deux côtes ne se répondent exactement ni en taille ni en torsion.
    for sens in (-1, 1):
        depart = p(-1.01, 12.41, 0.481 * sens)
        v = Z * sens
        s = r.uniform(10.731, 16.22)
        p0 = p(-0.618, r.uniform(10.71, 12.167), 5.973 * sens)
        p1 = p(0.93, r.uniform(6.11, 9.24), s * 0.816 * sens)
        p2 = p(2.128, 2.117, s * sens)
        p3 = p(3.13, -2.729, (s + 1.472) * sens)
        long = [depart, p0, p1, p2, p3]
        ep = [1.863, 1.43, 1.13, 0.91, 0.551]
        if (k + sens) % 6 == 2:
            long = long[:3]
            ep = [1.877, 1.347, 1.067]
            disque(o, p1, (p1 - p0).normalized(), 0.841, 0.19, "947557", GRÈS, 8)
        o.courbe(long, ep, ton, GRÈS, 9)
        c.courbe(long, ep, ton, ROC, 7)
        o.courbe(
            [q - X * e * 0.794 for q, e in zip(long, ep)], [0.252 * e for e in ep], r.choice(COTES), ROC, 6
        )
        o.boule(p0, (1.844, 1.526, 1.871), r.choice(COTES), GRÈS, 8, 4, 0.098)
        for j in range(5):
            q = p0.lerp(p1, 0.197 + j * 0.09)
            o.poutre(q - X * 1.146 - Y * 0.497, q - X * 1.251 + v * 0.419, 0.126, COTES[2], GRÈS)
        if k % 3 == 0:
            t = p0 + v * 7.77 + Y * 4.716
            fin = t + X * 3.94 + Y * 3.71 + v * 3.45
            o.courbe([p0, t, fin], [1.423, 0.848, 0.065], COTES[1], GRÈS, 8)
            o.courbe(
                [p0.lerp(t, 0.745), t - X * 1.66 + Y * 4.71, t - X * 4.741 + Y * 6.92],
                [0.81, 0.433, 0.048],
                LAIT,
                ROC,
                7,
            )
    t = p(0.0, 13.0, 0.0)
    o.fut(t - X * 5.61, t + X * 5.61, 1.44, 1.79, ton, GRÈS, 9)
    for i in (-1, 1):
        disque(o, t + X * 4.871 * i, X, 1.879, 0.758, COTES[0], GRÈS, 10)
    haut = t + Y * (8.68 + 0.46 * sin(k)) + X * 4.51
    o.courbe(
        [t, t + Y * 2.52, t + Y * 5.843 + X * 1.539, haut],
        [2.227, 1.517, 0.891, 0.061],
        r.choice(COTES),
        GRÈS,
        8,
    )
    for i in (-1, 1):
        anneau(o, t + X * i * 2.118, X, Y, 1.21, 0.311, CLAIR, ROC, 11)
    g.ajouter(OS, o, c)


def prairie(g, k):
    nom = f"Souffle{k}"
    o = g.lot(HERBES, nom, "Landes du chas", modele=True)
    r = Random(74643 + k)
    for i in range(14):
        v = d(i * 2.394)
        t = v * r.uniform(0.233, 1.327) - Y * 0.14
        for j in range(6):
            u = d(i + j * 2.296)
            tige = u * r.uniform(0.122, 0.337) + Y * r.uniform(0.373, 0.988)
            feuille(o, t, tige, u.cross(Y) * r.uniform(0.022, 0.082), r.choice(LIMBES), vent=14.0)
        if i % 4 == 0:
            v = t + Y * r.uniform(0.583, 1.064)
            o.poutre(t, v, 0.018, VERT, TRONC)
            corolle(o, v, X, Z, 0.149, (GIVRE, LAIT, "e8ae42", "bb512e")[k % 4], nb=6, bouton=OR)
    g.ajouter(HERBES, o)
    nom = f"Escarpe{k}"
    o = g.lot(PITONS, nom, "Schistes de l'ornière", modele=True)
    c = g.contact(PITONS, nom)
    for i in range(7):
        a = d(i * 2.396)
        t = a * (i * 0.416) - Y * 0.281
        h = r.uniform(0.774, 1.918)
        couleurs = COTES if k > 2 else ROCLES
        ton = r.choice(couleurs)
        o.courbe([t - Y, t, t + a * 0.318 + Y * h], [1.023, 0.754, 0.251], ton, ROC, 6)
        c.fut(t - Y, t + a * 0.318 + Y * h, 0.966, 0.256, ton, ROC, 5)
    g.ajouter(PITONS, o, c)


def halte(g, ligne, i):
    q = p(*ligne.position(ligne.fin * 0.497))
    u = d(ligne.angle(ligne.fin * 0.5))
    v = u.cross(Y)
    cle = "lexio_chas_" + str(i)
    o = g.lot(cle, f"Carillon{i}")
    c = g.contact(cle, f"Carillon{i}")
    for s in (-1, 1):
        h = q + v * 3.11 * s
        o.fut(h - Y * 2.19, h + Y * 4.396, 0.761, 0.233, ROCLES[i], ROC, 6)
        c.fut(h - Y * 2.19, h + Y * 4.396, 0.751, 0.233, GRIS, ROC, 6)
        o.fut(h + Y * 4.163, h + Y * 4.429, 0.416, 0.351, OR, LAITON, 6)
    o.courbe(
        [q + Y * 4.268 + v * (j * 0.811) + Y * (0.022 * (16 - j * j)) for j in range(-4, 5)],
        0.106,
        BRUN,
        BOIS,
        8,
    )
    for j in range(-6, 7):
        t = q + Y * 4.318 + v * 0.427 * j
        u1 = t - Y * (0.531 + 0.618 * cos(1.47 * j + i) ** 2)
        o.poutre(t, u1, 0.023, OR, LAITON)
        o.fut(u1, u1 - Y * 0.226, 0.086, 0.041, OR, CUIVRE, 7)
        disque(o, u1 - Y * 0.241, Y, 0.045, 0.089, GIVRE, LAMPE, 7)
    g.eclairer(q + Y * 3.18, GIVRE, 7.23, 1.591)
    g.ajouter(cle, o, c)


def construire(g, relief, plans):
    r = Random(79477)
    gorge, plaine = plans[3], plans[16]
    agrement(g, relief, gorge, plaine)
    for k in range(6):
        piton(g, k)
        prairie(g, k)
    for k in range(9):
        vertebre(g, k)
    for i, ligne in enumerate(traverses(relief, gorge)):
        halte(g, ligne, i)
        for j in range(16, int(ligne.fin) - 16, 4):
            q = sol(relief, ligne, j, 2.531 if i == 0 else -2.531)
            g.pose(HERBES, f"Souffle{i}", q, ligne.angle(j), 0.613, 91)
    arche(g, relief, gorge, 432.0)
    # Trois rideaux irréguliers. Réserver les deux issues du chas et les embranchements.
    for sens in (-1, 1):
        for bande in range(3):
            s = 35.0 + r.uniform(4.0, 37.0)
            while s < 898.0:
                lateral = sens * r.uniform(*((13.81, 31.0), (34.0, 56.0), (61.0, 102.0))[bande])
                e = r.uniform(0.413, 1.049) if bande == 0 else r.uniform(0.881, 1.86)
                q = sol(relief, gorge, s, lateral)
                h = min((99.0 - q.y) / 39.83, e * r.uniform(0.713, 1.347))
                if h > 0.25 and not prise(s, lateral, 10.36 * e) and (bande or abs(s - 432.0) > 19.0):
                    g.pose(PITONS, f"Schiste{r.randrange(6)}", q, r.uniform(-pi, pi), (e, h, e))
                s += r.uniform(15.7, 27.7)
    for axe, debut, fin, blanc in ((gorge, 18.0, 911.0, False), (plaine, 239.0, 998.0, True)):
        for sens in (-1, 1):
            s = debut + r.uniform(1.0, 9.0)
            while s < fin:
                distance = sens * r.uniform(4.39, 20.23)
                if blanc or not prise(s, distance, 1.95):
                    q = sol(relief, axe, s, distance)
                    g.pose(
                        HERBES,
                        f"Souffle{r.randrange(6)}",
                        q,
                        r.uniform(-pi, pi),
                        r.uniform(0.634, 1.31),
                        98,
                    )
                    if abs(distance) > 7.8 and r.random() < 0.66:
                        e = r.uniform(0.48, 1.042)
                        if blanc or not prise(s, distance, 3.8 * e):
                            k = r.randrange(3) + (3 if blanc else 0)
                            g.pose(PITONS, f"Escarpe{k}", q, r.uniform(-pi, pi), e, 157)
                s += r.uniform(2.53, 6.81)
    # La route 16 longe d'abord la chaîne puis traverse les grandes côtes au point 28.
    for i in range(-13, 14):
        s = 612.0 + 11.0 * i
        t = sol(relief, plaine, s, 1.28 * sin(i * 0.619))
        h = (0.726 + 0.534 * cos(i * pi / 32.0)) * (1.0 + 0.037 * sin(i * 2.39))
        g.pose(OS, f"Calcaire{(i + 13) % 9}", t, plaine.angle(s, 4.7), (1.04, h, h * 0.928))
    for j in range(34):
        s = r.uniform(385.0, 874.0)
        ecart = r.uniform(15.0, 43.0) * r.choice((-1, 1))
        t = sol(relief, plaine, s, ecart)
        g.pose(PITONS, f"Escarpe{r.choice((3, 4, 5))}", t, r.uniform(-pi, pi), r.uniform(0.978, 2.273))


def eboulis(g):
    """Chaussée bordée de silex, de campanules et d'éclats d'ambre sous les côtes."""
    for k in range(5):
        r = Random(5196 + k)
        nom = f"Grave{k}"
        o = g.lot(HERBES, nom, "Gravières", modele=True)
        for i in range(23):
            q = p(r.uniform(-2.87, 2.88), r.uniform(-0.135, -0.013), r.uniform(-0.67, 0.66))
            hauteur = r.uniform(0.112, 0.579)
            couleur = r.choice(COTES if k > 2 else ROCLES)
            o.boule(q, (hauteur * 0.92, hauteur * 0.733, hauteur * 0.731), couleur, ROC, 6, 3, 0.18)
            if i % 7 == 0:
                u = d(2.396 * i)
                a = q + u * 0.129 + Y * (1.231 * hauteur)
                o.fut(q, a, 0.114, 0.137, (OR, GIVRE, CLAIR, "9d6551", LAIT)[k], ÉMAIL, 5)
                o.fut(a, a + Y * 0.167, 0.137, 0.018, LAIT, GRÈS, 5)
        for i in range(4):
            q = p(r.uniform(-1.718, 1.71), -0.07, r.uniform(-0.34, 0.34))
            v = d(k * 2.39 + i)
            sommet = q + Y * r.uniform(0.713, 1.154) + v * 0.24
            o.courbe([q, q.lerp(sommet, 0.76) - v * 0.258, sommet], [0.021, 0.014, 0.017], VERT, TRONC, 5)
            corolle(o, sommet, X, Z, 0.149, ("92c6de", LAIT, "664c92", "ffb64c", "da7651")[k], nb=5)
            for j in range(5):
                u = d(i + j * 2.397)
                feuille(o, q, u * 0.381 + Y * 0.47, u.cross(Y) * 0.096, r.choice(LIMBES))
        g.ajouter(HERBES, o)


def agrement(g, relief, gorge, plaine):
    eboulis(g)
    r = Random(914)
    for axe, deb, fin in ((gorge, 18.0, 911.0), (plaine, 273.0, 882.0)):
        gorge_ligne = axe is gorge
        for sens in (-1, 1):
            s = deb + r.random() * 4.6
            while s < fin:
                distance = (4.39 if gorge_ligne else 3.26) + r.uniform(0.0, 1.02)
                if not gorge_ligne or not prise(s, sens * distance, 1.17):
                    q = sol(relief, axe, s, sens * distance)
                    k = r.randrange(3) if gorge_ligne else 3 + r.randrange(2)
                    g.pose(
                        HERBES,
                        f"Grave{k}",
                        q,
                        axe.angle(s, 4.0) + r.uniform(-0.17, 0.17),
                        r.uniform(0.638, 1.02),
                        82,
                    )
                s += r.uniform(4.44, 11.31)
    # Quatre grandes branches latérales de l'arête blanchie.
    for j, (s, sens, e) in enumerate(
        ((477.0, 1, 0.87), (532.0, -1, 0.61), (674.0, 1, 0.831), (719.0, -1, 0.921))
    ):
        n = round((s - 612.0) / 11.0)
        s = 612.0 + 11.0 * n
        q = sol(relief, plaine, s, 1.28 * sin(n * 0.619))
        h_base = (0.726 + 0.534 * cos(n * pi / 32.0)) * (1.0 + 0.037 * sin(n * 2.39))
        u = d(plaine.angle(s, 7.0))
        v = u.cross(Y) * sens
        cle = "lexio_fourches" + str(j // 2)
        o = g.lot(cle, f"Corail{j}")
        depart = q + Y * (13.0 * h_base)
        jalons = [
            depart,
            q + v * 19.42 + Y * 21.31 * e,
            q + v * 33.83 - u * 6.395 + Y * 19.17 * e,
            q + v * 44.171 - u * 22.576 + Y * 9.163 * e,
            q + v * 49.318 - u * 32.38 - Y * 2.484,
        ]
        o.courbe(jalons, [1.812, 1.914, 1.376, 1.091, 0.39], LAIT, ROC, 8)
        for k, t in enumerate(jalons[1:-1]):
            a = t + Y * e * 11.74 + u * (8.56 - 3.274 * k)
            h = a + Y * e * 7.71 - u * 4.77
            o.courbe([t, a, h], [1.196, 0.67, 0.092], COTES[k], ROC, 7)
            o.courbe(
                [a - Y * 3.13, a - u * 3.48 + v * 5.16, h + v * 11.72 - Y * 4.166],
                [0.81, 0.634, 0.031],
                LAIT,
                ROC,
                6,
            )
            for i in range(4):
                z = t.lerp(a, 0.273 + i * 0.131)
                disque(o, z, (a - t).normalized(), 1.063 - i * 0.112, 0.171, COTES[2], GRÈS, 8)
        g.ajouter(cle, o)
