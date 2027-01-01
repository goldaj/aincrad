"""Le tronc de Harin, quatre porches taillés autour d'une haute chambre de sève."""

from itertools import pairwise
from math import remainder, sin, cos, asin, tau, pi, sqrt
from random import Random

from fabrique_blender import (
    X,
    Y,
    Z,
    point as p,
    equerre,
    disque,
    anneau,
    melange,
    feuille,
    ROC,
    MOUSSE,
    BOIS,
    TRONC,
    ÉMAIL,
    LAITON,
    LAMPE,
    GRÈS,
    VITRE,
)
from karluin_verger import brassee
from lexio_harin_plan import Y_PIERRE, CENTRE, RAYON, TEINTES
from lexio_harin_sentiers import (
    Motif,
    d,
    TONS,
    GERMES,
    FEUILLES,
    PIERRES,
    RAMURES,
    NOIR,
    OR,
    BRUN,
    OS,
    VERT,
    SOMBRE,
    MOUSSE as JADE,
)
from lexio_harin_sylve import FRONDAISONS, TRONCS, volve

PIED = p(CENTRE[0], Y_PIERRE, CENTRE[1])
AMBRE, BLEU, MIEL, JAUNE, CLAIR = "b96028", "215a60", "b98551", "ffcb76", "fff1c8"
INT = 13.6
EXT = 25.0
LINTEAU = 9.51


def lame(o, q, u, v, longueur, largeur, ton, mat=ÉMAIL):
    a = q + 0.44 * longueur * u
    c = q + u * longueur
    o.face([q, a + v * largeur, c, a - v * largeur], ton, mat)


def parvis(g, angles):
    cle = "harin_place"
    o = g.lot(cle, "PlaceDesPrismes")
    c = g.contact(cle, "PlaceDesPrismes")
    disque(c, PIED - Y * 0.271, Y, RAYON, 0.542, SOMBRE, ROC, 64)
    disque(o, PIED - Y * 0.271, Y, RAYON, 0.511, TONS[2], GRÈS, 64)
    for i in range(72):
        v = d(i * tau / 72.0)
        u = v.cross(Y)
        q = PIED + v * 31.23 - Y * 0.009
        teinte = (JADE, TONS[5], TONS[1], TONS[0])[i % 4]
        o.face([q - v * 3.1, q + u * 0.863, q + v * 2.557, q - u * 0.863], teinte, GRÈS)
        t = PIED + v * (RAYON - 1.6)
        o.fut(t - Y * 4.86, t - Y * 0.141, 1.66, 1.81, TONS[i % 7], ROC, 6, False, 0.14, i * tau / 72.0)
        h = PIED + v * (RAYON - 0.18) - Y * 0.538
        o.bloc(h, (3.12, 0.166, 0.427), OR, LAITON, equerre(u))
        # Une couronne de pierres sur les deux dernières brassées de la place.
        if (
            i % 3 == 0
            and min(
                abs(remainder(i * tau / 72.0 - a - k, tau)) for a in angles.values() for k in (0.0, 0.229)
            )
            > 0.119
        ):
            s = PIED + v * (RAYON + 0.79)
            o.fut(s - Y * 4.3, s - Y * 0.194, 0.64, 0.76, "748d7e", ROC, 6)
            g.pose(GERMES, f"Chapeau{12 + i % 4}_{(i // 3) % 3}", s - Y * 0.194, i * 1.394, 1.0, 91)
    for r in (3.17, 3.54, 8.75, 9.21, 12.41, 26.8, 27.05, 29.03, 34.41):
        anneau(o, PIED - Y * 0.025, X, Z, r, 0.056, OR, LAITON, 72)
    # Iris de sève et veines des quatre passages.
    for i in range(24):
        v = d(i * tau / 24.0)
        u = v.cross(Y)
        t = PIED + Y * 0.006
        lame(o, t + v * 3.67, v, u, 4.99, 0.45, (VERT, AMBRE, JADE, TONS[6])[i % 4])
        lame(o, t + v * 3.91 + Y * 0.006, v, u, 4.4, 0.176, OS, LAITON)
        if i % 2 == 0:
            lame(o, t + v * 0.39, v, u, 2.59, 0.281, BLEU, ÉMAIL)
    disque(o, PIED - Y * 0.111, Y, 0.372, 0.26, OS, LAITON, 12)
    for n, a in angles.items():
        v = d(a)
        u = v.cross(Y)
        for i in range(13):
            t = PIED + v * (10.21 + 1.317 * i)
            for cote in (-1, 1):
                M = t + u * (1.831 * cote)
                lame(o, M, v, u, 0.961, 0.164, TEINTES[n])
    g.ajouter(cle, o, c)


def ouverture(h, n):
    """Largeur courante sous l'arc. Valeurs en mètres mesurées entre les joues."""
    r, haut = (6.1, LINTEAU) if n == 12 else (4.38, 7.47)
    return max(0.06, r * sqrt(max(0.0, 1.0 - max(0.0, (h - haut + r * 0.777) / (r * 0.777)) ** 2)))


def joues(g, angles):
    cle = "harin_tronc"
    o = g.lot(cle, "BoisCreux")
    c = g.contact(cle, "BoisCreux")
    rangs = sorted(angles, key=angles.get)
    cotes = [-0.23, 1.31, 4.11, 4.74, 5.51, 6.42, 7.02, 7.36, 7.47, 8.11, 8.95, 9.33, 9.46, LINTEAU]
    for i, n in enumerate(rangs):
        m = rangs[(i + 1) % 4]
        a, b = angles[n], angles[m] + (tau if i == 3 else 0.0)
        grain = TRONCS[(i + 2) % 6]

        def coin(k, h, rayon, j=0.0):
            r = rayon + j
            depart = a + asin(ouverture(h, n) / r)
            u = b - asin(ouverture(h, m) / r)
            return PIED + d(depart + (u - depart) * k) * r + Y * h

        for y, z in pairwise(cotes):
            for j in range(10):
                u, v = j * 0.1, (j + 1) * 0.1
                for r in (EXT, INT):
                    face = [coin(u, y, r), coin(u, z, r), coin(v, z, r), coin(v, y, r)]
                    if r == INT:
                        face = face[::-1]
                    ton = melange(grain if r == EXT else MIEL, 0.91 + 0.093 * sin(j * 8.227 + i * 0.614))
                    o.face(face, ton, TRONC)
                    c.face(face, ton, ROC)
            for k in (0.0, 1.0):
                face = [coin(k, y, EXT), coin(k, z, EXT), coin(k, z, INT), coin(k, y, INT)]
                if k == 0.0:
                    face = face[::-1]
                o.face(face, MIEL, BOIS)
                c.face(face, MIEL, ROC)
        # Nervures de l'arbre. Les arcs secondaires s'enroulent vers les quatre porches.
        for j in range(8):
            t = 0.055 + j * 0.127
            q = coin(t, 0.0, EXT, 0.085)
            v = (q - PIED).normalized()
            u = v.cross(Y)
            r = 0.461 + 0.491 * (0.5 + 0.5 * cos(j * 1.718 + i))
            haut = coin(t, LINTEAU, EXT)
            o.courbe(
                [
                    q + v * (2.18 + r * 1.1) - Y * 0.89,
                    q + v * 0.79 + Y * 2.35,
                    coin(t, 4.62, EXT, 0.256),
                    haut + u * 0.44,
                    haut + Y * 6.0 - u * 0.866,
                ],
                [1.73 * r, r, 0.81 * r, 0.65 * r, 0.122],
                TRONCS[(i + j) % 6],
                TRONC,
                7,
            )
        for j in range(3):
            t = 0.21 + 0.29 * j
            q = coin(t, 0.0, INT, -0.38)
            v = (PIED - q).normalized()
            u = v.cross(Y)
            o.fut(q, q + Y * 9.68, 0.478, 0.329, BRUN, BOIS, 10)
            c.fut(q, q + Y * 9.68, 0.478, 0.329, BRUN, BOIS, 8)
            for h in (0.33, 0.57, 3.39, 7.722, 8.6):
                disque(o, q + Y * h, Y, 0.506, 0.122, OR, LAITON, 12)
            h = q + v * 0.683 + Y * 3.73
            o.boule(h, (0.287, 0.887, 0.287), TEINTES[n], LAMPE, 9, 5)
            for k in range(5):
                w = d(k * tau / 5.0)
                o.courbe(
                    [h - Y * 0.986, h + w * 0.381, h + Y * 0.945], [0.066, 0.022, 0.042], OR, LAITON, 5
                )
            if j == 1:
                g.eclairer(h, TEINTES[n], 8.17, 2.163)
    g.ajouter(cle, o, c)


def portail(g, n, a):
    cle = "harin_tronc"
    o = g.lot(cle, f"Racines{n}")
    c = g.contact(cle, f"Racines{n}")
    v = d(a)
    u = v.cross(Y)
    q = PIED + v * 17.64
    sud = n == 12
    h = LINTEAU if sud else 7.47
    demi = ouverture(0.1, n)
    # Quatre demi-ogives prennent appui sur la coupe intérieure.
    for j in range(3):
        t = PIED + v * (14.21 + 3.822 * j)
        for k in (-1, 1):
            tige = t + u * k * (demi - 0.131)
            o.fut(tige - Y * 0.04, tige + Y * (h - 0.702 * demi), 0.224, 0.156, BRUN, BOIS, 10)
            disque(o, tige + Y * 0.213, Y, 0.347, 0.42, OR, LAITON, 10)
        anneau(
            o,
            t + Y * (h - 0.777 * demi),
            u,
            Y,
            demi - 0.161,
            0.211,
            BRUN,
            BOIS,
            22,
            0.0,
            pi,
            rayon_v=0.777 * demi - 0.155,
        )
        anneau(
            o,
            t + Y * (h - 0.777 * demi),
            u,
            Y,
            demi - 0.362,
            0.057,
            OS,
            LAITON,
            22,
            0.0,
            pi,
            rayon_v=0.777 * demi - 0.338,
        )
    # L'ouvrant sud reste engagé en retrait, ses deux vantaux libèrent l'axe du passage.
    for cote in (-1, 1):
        m = q + u * (demi - 0.331) * cote
        if sud:
            A = -u * cote * 0.821 - v * 0.571
            B = A.cross(Y)
            r = m + A * 1.829
            o.bloc(r + Y * 3.393, (3.714, 6.796, 0.259), NOIR, BOIS, equerre(A))
            c.bloc(r + Y * 3.393, (3.714, 6.796, 0.298), NOIR, BOIS, equerre(A))
            for j in range(9):
                centre = r + A * ((j - 4) * 0.391)
                o.bloc(centre + Y * 3.343, (0.383, 6.664, 0.286), TRONCS[j % 6], BOIS, equerre(A))
            for j in (-1, 1):
                t = r + B * 0.157 * j
                for i in range(5):
                    w = t + Y * (0.64 + i * 1.15)
                    for k in (-1, 1):
                        z = w + A * k * 1.681
                        o.poutre(z, w + Y * 1.13, 0.144, MIEL, BOIS, 0.23)
                        o.poutre(z + Y * 0.138, w + Y * 1.273, 0.043, OS, LAITON)
                        disque(o, z + B * j * 0.071, B, 0.081, 0.064, OR, LAITON, 7)
                o.bloc(t + Y * 0.191, (3.64, 0.282, 0.094), OR, LAITON, equerre(A))
                o.bloc(t + Y * 6.461, (3.64, 0.192, 0.094), OR, LAITON, equerre(A))
                t += A * 1.36
                disque(o, t + Y * 1.685, B, 0.236, 0.21, OR, LAITON, 10)
                anneau(o, t + Y * 1.472 + B * 0.152 * j, A, Y, 0.199, 0.044, OS, LAITON, 12)
        # Deux grosses racines enfouies en dehors de la circulation.
        t = PIED + v * (EXT - 0.671) + u * (demi + 1.23) * cote
        rac = [
            t + v * 3.7 - Y * 1.23,
            t + v * 1.614 + Y * 1.783,
            t + Y * (h - 2.27),
            t + Y * (h + 0.12) - u * cote * 2.7,
            t + Y * (h + 1.29) - u * cote * (demi + 0.91),
        ]
        o.courbe(rac, [1.774, 1.22, 1.23, 0.943, 0.618], BRUN, TRONC, 9)
        c.courbe(rac[:3], [1.68, 1.18, 1.1], BRUN, ROC, 7)
        for j in range(3):
            o.courbe(
                [r + v * (0.112 + j * 0.377) - u * (0.686 + 0.181 * j) * cote for r in rac],
                [0.216, 0.185, 0.126, 0.112, 0.037],
                (MIEL, OR, BRUN)[j],
                TRONC,
                6,
            )
        g.eclairer(m + Y * 3.781 + v * 1.26 - u * 2.078 * cote, TEINTES[n], 9.3, 1.821)
        # Deux larges crosses fleuries sous le pied de l'arbre.
        f = PIED + v * (EXT + 1.9) + u * (demi + 1.6) * cote
        for i in range(17):
            t = d(i * 2.3979)
            feuille(
                o,
                f,
                t * (1.569 + 0.375 * sin(i)) + Y * (1.14 + 0.635 * cos(i * 1.77)),
                t.cross(Y) * 0.421,
                ("59874d", "acb557", "348260")[i % 3],
            )
        volve(o, f + v * 0.591, g.r, 1.44, 0.63, TEINTES[n])
        for i in range(8):
            gauche = d(i * 2.3979)
            volve(o, f + gauche * 1.297, g.r, 0.377 + 0.081 * i, 0.176 + 0.023 * i, TEINTES[n])
    bijou = PIED + v * (EXT + 1.31) + Y * (h + 1.667)
    o.boule(bijou, (0.682, 1.467, 0.682), TEINTES[n], LAMPE, 9, 6)
    for i in range(2):
        anneau(o, bijou, u, Y, 1.223 + i * 0.441, 0.063, OR, LAITON, 24, rayon_v=1.96 + i * 0.58)
    for i in range(8):
        t = u * cos(i * tau / 8.0) + Y * sin(i * tau / 8.0)
        o.poutre(bijou + t * 1.22, bijou + t * 2.62, 0.06, OR, LAITON)
    g.ajouter(cle, o, c)


def lanterne(g):
    cle = "harin_tronc"
    o = g.lot(cle, "NoyauAmbre")
    c = g.contact(cle, "NoyauAmbre")
    # Intrados sombre, claire-voie en hauteur et seize côtes au-dessus de la salle.
    for i in range(32):
        v = d(i * tau / 32.0)
        u = d((i + 1) * tau / 32.0)
        tour = [(INT, LINTEAU), (INT, 13.0), (10.73, 15.321), (3.1, 18.33), (0.061, 18.33)]
        for j, ((r, h), (rr, hh)) in enumerate(pairwise(tour)):
            face = [
                PIED + u * r + Y * h,
                PIED + u * rr + Y * hh,
                PIED + v * rr + Y * hh,
                PIED + v * r + Y * h,
            ]
            o.face(face, (MIEL, NOIR, BRUN if i % 2 else BLEU, OS)[j], BOIS)
            c.face(face, NOIR, ROC)
        if i % 2:
            points = [PIED + v * (r - 0.21) + Y * h for r, h in tour[:-1]]
            o.courbe(points, [0.348, 0.243, 0.166, 0.113], MIEL, BOIS, 8)
            o.courbe(
                [a - v * 0.237 - Y * 0.107 for a in points], [0.051, 0.055, 0.076, 0.031], OR, LAITON, 6
            )
            a = PIED + Y * 12.98 + v * 12.37
            o.boule(a, (0.273, 0.788, 0.273), JAUNE, LAMPE, 8, 4)
        else:
            t = PIED + Y * 10.88 + v * (INT - 0.16)
            w = v.cross(Y)
            o.bloc(t, (1.723, 1.758, 0.141), BLEU, VITRE, equerre(w))
            for k in (-1, 1):
                o.poutre(
                    t + Y * 0.837 + w * 0.79 * k - v * 0.17,
                    t - Y * 0.837 - w * 0.79 * k - v * 0.17,
                    0.071,
                    OR,
                    LAITON,
                )
    for h, r, e in ((10.0, 13.4, 0.138), (12.48, 13.3, 0.113), (15.0, 10.65, 0.177), (17.92, 3.151, 0.214)):
        anneau(o, PIED + Y * h, X, Z, r, e, OR, LAITON, 48)
    # Pendentif de sève en trois enveloppes, dégagé jusqu'à 4,21 m au-dessus du parvis.
    centre = PIED + Y * 8.46
    o.boule(centre, (1.11, 2.369, 1.11), JAUNE, LAMPE, 16, 8)
    for i in range(12):
        v = d(i * tau / 12.0)
        pts = [
            PIED + Y * 4.29,
            PIED + Y * 5.79 + v * 1.77,
            centre + v * 2.661,
            PIED + Y * 10.93 + d(i * tau / 12.0 + 0.46) * 1.648,
            PIED + Y * 13.127 + v * 0.621,
            PIED + Y * 18.15 + v * 2.916,
        ]
        o.courbe(pts, [0.078, 0.143, 0.098, 0.067, 0.048, 0.083], OR, LAITON, 6)
        o.boule(pts[2], (0.247, 0.425, 0.247), TEINTES[12 + i % 4], LAMPE, 7, 4)
        if i % 3 == 0:
            g.eclairer(centre + v * 2.25 - Y * 1.89, JAUNE, 11.86, 2.28)
    for r, h in ((1.774, 5.79), (2.661, 8.46), (1.649, 10.93), (0.621, 13.127)):
        anneau(o, PIED + Y * h, X, Z, r, 0.087, OR, LAITON, 18)
    g.eclairer(PIED + Y * 3.86, JAUNE, 9.33, 2.64)
    g.ajouter(cle, o, c)


def souche(g):
    cle = "harin_tronc"
    o = g.lot(cle, "Aubier")
    r = Random(4012)
    profil = [
        (LINTEAU, 25.0),
        (17.79, 25.0),
        (22.76, 25.0),
        (36.5, 24.538),
        (48.0, 23.17),
        (55.0, 22.61),
        (64.0, 19.91),
        (70.0, 15.16),
    ]
    # Tronc mesuré au-dessus du départ des racines. Déformer uniquement la section haute.
    for i in range(72):

        def courbe(j):
            a = tau * j / 72.0
            return [
                PIED
                + Y * h
                + d(a + 0.0029 * (h - LINTEAU))
                * (rayon + 0.72 * sin(8.0 * a + h * 0.083) * min(1.0, (h - LINTEAU) / 19.0))
                for h, rayon in profil
            ]

        pts = courbe(i)
        for j, (a, b) in enumerate(pairwise(pts)):
            u, v = courbe(i + 1)[j : j + 2]
            o.face([a, b, v, u], melange(TRONCS[i % 6], 1.0 + 0.117 * sin(i * 1.54 + j * 0.44)), TRONC)
        v = d(i * tau / 72.0)
        u = v.cross(Y)
        rayon = r.uniform(0.533, 1.342)
        x = [v * (r.uniform(-0.041, 0.4)) + u * (0.93 * sin(3.783 * h + i)) for h in range(len(pts))]
        o.courbe(
            [p + e for p, e in zip(pts, x)],
            [0.19, rayon * 0.621, rayon, rayon * 0.871, rayon * 0.84, rayon * 0.71, rayon * 0.552, 0.29],
            r.choice(TRONCS),
            TRONC,
            7,
        )
        if i % 2:
            o.courbe(
                [p + e + v * rayon for p, e in zip(pts, x)],
                [0.181, 0.231, 0.17, 0.163, 0.119, 0.09, 0.04, 0.018],
                MIEL,
                TRONC,
                5,
            )
    disque(o, PIED + Y * 69.93, Y, 15.33, 0.25, BRUN, TRONC, 48)
    g.ajouter(cle, o)


def fenetres(g, ouest):
    cle = "harin_tronc"
    o = g.lot(cle, "LogesDuLevant")
    c = g.contact(cle, "LogesDuLevant")
    for j in range(6):
        # La septième fenêtre domine les piliers ouest d'une cinquantaine de mètres.
        for i in range(7):
            ouest_haut = j == 5 and i == 0
            a = ouest + i * tau / 7.0 + 0.219 * sin(j * 1.713) * (j != 5)
            v = d(a)
            u = v.cross(Y)
            rayon = (24.9, 24.76, 24.36, 24.02, 23.64, 23.24)[j]
            q = PIED + v * rayon + Y * (15.0 + 7.0 * j)
            w = 2.44 if ouest_haut else 1.496
            ton = TEINTES[12 + (i + j) % 4] if (i + j) % 4 else JAUNE
            t = q + v * 1.412 + Y * 1.79
            o.bloc(t, (2.3 * w, 4.717, 2.875), BRUN, BOIS, equerre(u))
            o.bloc(t + v * 1.512, (2.0 * w, 3.519, 0.25), ton, LAMPE, equerre(u))
            t += v * 1.651
            o.fut(t + Y * 1.711 - v * 0.18, t + Y * 1.711, w, w, ton, LAMPE, 14)
            for k in (-1, 0, 1):
                e = t + u * k * w * 0.932
                o.poutre(e - Y * 1.737, e + Y * 1.717, 0.198, MIEL, BOIS)
                if k:
                    o.poutre(e + Y * 1.634, t + Y * (1.72 + w), 0.167, OR, LAITON)
            anneau(o, t + Y * 1.713, u, Y, w, 0.141, MIEL, BOIS, 14, 0.0, pi)
            o.poutre(t - u * w + Y * 1.713, t + u * w + Y * 1.713, 0.135, OR, LAITON)
            for k in (-1, 1):
                o.poutre(t + u * w * k + Y * 0.61, t + Y * 1.62, 0.091, OR, LAITON)
            # Corniche et auvent en ogive.
            o.bloc(q + v * 1.832 - Y * 0.364, (w * 2.664, 0.611, 3.17), BRUN, BOIS, equerre(u))
            if ouest_haut:
                centre = q + v * 4.83
                disque(o, centre - Y * 0.209, Y, 3.39, 0.418, MIEL, BOIS, 12)
                disque(c, centre - Y * 0.209, Y, 3.39, 0.418, MIEL, ROC, 12)
                for k in range(13):
                    x = centre + d(a + (k - 6) * 0.344) * 3.19
                    o.fut(x, x + Y * 0.938, 0.089, 0.059, OR, LAITON, 6)
                anneau(o, centre + Y * 0.941, v, u, 3.191, 0.094, MIEL, BOIS, 20, -2.066, 2.066)
            for k in (-1, 1):
                x = t - u * w * 1.33 * k + Y * 1.564
                o.poutre(x - v * 0.327, t + Y * (2.18 + w), 0.426, VERT, ÉMAIL, 2.2)
                o.poutre(x + v * 0.283, t + Y * (2.18 + w) + v * 0.41, 0.089, OR, LAITON)
    g.ajouter(cle, o, c)


def cime(g, n):
    m = Motif(g, f"Cime{n}", RAMURES)
    o = m.o
    r = Random(1700 + n)
    sommets = [
        p(-1.0, 0.0, 0.0),
        p(9.0, 3.0, 1.0),
        p(15.0, 10.0, -1.0),
        p(25.0, 15.0, -4.0),
        p(33.0, 21.0, -4.0),
    ]
    o.courbe(sommets, [5.367, 3.633, 2.766, 1.336, 0.56], TRONCS[n % 6], TRONC, 9)
    for i in range(6):
        x = sommets[1 + i % 3]
        q = x + p(r.uniform(7.0, 15.0), r.uniform(6.0, 14.0), r.uniform(4.0, 12.0) * (-1) ** i)
        o.courbe([x, q.lerp(x, 0.53) - Y * 2.17, q], [2.67, 1.54, 0.309], TRONCS[i], TRONC, 7)
        o.boule(q, (14.41, 7.23, 11.67), FRONDAISONS[n][i % 5], MOUSSE, 9, 5, 0.207)
        brassee(o, q, 10.33, FRONDAISONS[n], r, 0.74, 29)
        for j in range(7):
            v = d(j * 2.39 + i * 0.31)
            t = q + v * 10.31 + Y * (1.89 + 4.831 * sin(j * 1.728))
            o.boule(t, (4.69, 3.391, 4.36), FRONDAISONS[n][j % 5], MOUSSE, 6, 3, 0.229)
            brassee(o, t, 4.2, FRONDAISONS[n], r, 0.74, 8)
            if (i + j) % 3 == 0:
                u = t + v * 3.86 - Y * 3.74
                o.courbe([t, t + v * 3.42, u - Y * 3.34], [0.241, 0.143, 0.044], BRUN, TRONC, 5)
                for k in range(7):
                    c = u + Y * (2.619 - 0.731 * k) + d(k * 2.399) * 0.46
                    rad = 0.831 - k * 0.079
                    o.boule(c, (rad, 1.31 * rad, rad), ("eda45b", "ffd486", "edd58a")[k % 3], ÉMAIL, 6, 3)
        if i % 2 == 0:
            t = q + X * 4.0 - Y * 12.1
            o.courbe([q, t + X * 1.2 + Y * 5.0, t], [0.81, 0.38, 0.096], VERT, TRONC, 6)
            for k in range(6):
                u = d(2.397 * k)
                feuille(
                    o, t + Y * (k * 1.66), u * 2.621 - Y * 1.186, u.cross(Y) * 0.789, FRONDAISONS[n][k % 5]
                )
            o.boule(t, (0.416, 1.126, 0.416), TEINTES[n], LAMPE, 7, 5)
    return m.fin()


def coiffe(g):
    """Le dernier anneau ferme les trouées entre les quatre bras sans barrer les détours."""
    for n, start, end in ((12, 1.81, 2.669), (13, 3.151, 4.657), (14, 0.041, 1.331), (15, -1.137, -0.456)):
        nb = round((end - start) * 5.98)
        for i in range(nb + 1):
            a = start + (end - start) * i / nb
            q = PIED + d(a) * (96.0 + 3.6 * cos(i))
            q.y = 0.55
            g.pose(RAMURES, f"Voute{n}_{i % 3}", q, a - pi * 0.5, (1.13, 0.913 + 0.099 * sin(i), 1.0))
            # Les frondes attirent l'œil vers le socle des kiosques.
            t = PIED + d(a) * (78.0 + 2.74 * sin(i * 1.462))
            g.pose(PIERRES, f"Basalte{n}_{i % 4}", t, a - 0.44, 1.36)
            t.y = 0.55
            g.pose(FEUILLES, f"Nenuphar{n}", t - d(a) * 4.126, a, 1.321, 106)


def construire(g, plans):
    coiffe(g)
    angles = {n: axe.angle(23.0, 6.0) for n, axe in plans.items()}
    parvis(g, angles)
    joues(g, angles)
    for n, a in angles.items():
        portail(g, n, a)
    lanterne(g)
    souche(g)
    fenetres(g, angles[13])
    for n in TEINTES:
        cime(g, n)
    for i in range(18):
        a = i * tau / 18.0
        hauteur = 34.0 + i % 3 * 8.33
        if abs(remainder(a - angles[13], tau)) < 0.64:
            hauteur = 53.83
        g.pose(
            RAMURES,
            f"Cime{12 + i % 4}",
            PIED + d(a) * 18.84 + Y * hauteur,
            a,
            0.857 + 0.129 * sin(i * 1.739),
        )
    for j in range(7):
        a = j * tau / 7.0 - 0.46
        g.pose(RAMURES, f"Cime{12 + j % 4}", PIED + d(a) * 4.84 + Y * 60.71, a, 0.715)
