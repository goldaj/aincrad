"""Petite eau de la cour. La digue retient la nappe au-dessus du vallon occidental."""

from math import cos, sin, pi, tau
from random import Random
from itertools import pairwise
from fabrique_blender import (
    X,
    Y,
    Z,
    point as p,
    radial as d,
    anneau,
    equerre,
    disque,
    melange,
    corolle,
    feuille,
    GRÈS,
    FER,
    LAITON,
    ÉMAIL,
    LAMPE,
    ROC,
)
from tours_blender import dalle
from passerelles_plan import Axe
from lexio_harin_sentiers import joint
from friben_chateau_plan import EAU, RIVE, bord, pont, hauteur
from friben_chateau_atelier import (
    PIERRE,
    LAIT,
    CRAIE,
    SABLE,
    OMBRE,
    OR,
    MIEL,
    ENCRE,
    CIEL,
    MER,
    FROID,
    VERT,
)

CLE = "cour_bassin"
FLEURS = "cour_fleurs_eau"
AZUR = "378e9d"


def garde(o, c, a, b, *, nombre=3):
    ton = ENCRE
    o.poutre(a + Y * 0.213, b + Y * 0.213, 0.12, SABLE, GRÈS, 0.194)
    o.poutre(a + Y * 1.032, b + Y * 1.032, 0.137, ton, FER, 0.17)
    o.poutre(a + Y * 0.956, b + Y * 0.956, 0.057, OR, LAITON)
    c.face([a, b, b + Y * 1.046, a + Y * 1.046], ton, FER)
    for k in range(nombre):
        t = a.lerp(b, k / nombre)
        z = a.lerp(b, (k + 1) / nombre)
        o.fut(t, t + Y * 1.082, 0.09, 0.072, PIERRE, GRÈS, 6)
        o.poutre(t + Y * 0.212, z + Y * 0.952, 0.047, ton, FER)
        o.poutre(z + Y * 0.212, t + Y * 0.952, 0.047, ton, FER)
    disque(o, a + Y * 1.061, Y, 0.148, 0.111, OR, LAITON, 8)


def feuilles(g):
    r = Random(882)
    for i, ton in enumerate((FROID, MIEL, "e28f96")):
        o = g.lot(FLEURS, f"Radeau{i}", modele=True)
        for j in range(7):
            t = d(j * 2.39) * r.uniform(0.46, 2.52) + Y * (0.011 * j)
            for k in range(6):
                a = d(k * tau / 6.0)
                feuille(
                    o,
                    t,
                    a * r.uniform(0.477, 0.756) + Y * 0.037,
                    a.cross(Y) * 0.226,
                    VERT if j % 2 else "78a54e",
                )
            if j % 2:
                corolle(o, t + Y * 0.174, X, Z, 0.338, ton, nb=10, relief=True)
        g.ajouter(FLEURS, o)


def digue(g, sol):
    feuilles(g)
    o = g.lot(CLE, "Miroir")
    c = g.contact(CLE, "Miroir")
    centre = p(-282.0, EAU, -304.0)
    r = Random(2008)

    def q(i, m, y):
        x, z = bord(i * tau / 96, m)
        return p(x, y, z)

    for i in range(96):
        a, b = q(i, 0.0, EAU), q(i + 1, 0.0, EAU)
        # Chaque triangle de l'eau rejoint un unique contour, qui reste sous la table de pierre.
        dalle(o, [centre, a, b], melange(AZUR, 1.0 + 0.037 * cos(i * 2.67)), ÉMAIL)
        for m, n, ton in (
            (0.0, 0.74, LAIT),
            (0.74, 1.176, MER),
            (1.176, 6.263, PIERRE),
            (6.263, 6.663, ENCRE),
        ):
            points = [
                q(i, m, RIVE - 0.016),
                q(i, n, RIVE - 0.016),
                q(i + 1, n, RIVE - 0.016),
                q(i + 1, m, RIVE - 0.016),
            ]
            dalle(o, points, melange(ton, 1.0 + 0.048 * sin(i)), GRÈS)
            dalle(c, points, PIERRE, ROC)
        x, z = q(i, 6.653, 0.0), q(i + 1, 6.653, 0.0)
        h = min(hauteur(sol, t.x, t.z) for t in (x, z, (x + z) * 0.5)) - 1.721
        x.y = z.y = h
        haut, fin = q(i, 6.653, RIVE - 0.017), q(i + 1, 6.653, RIVE - 0.017)
        for lot in o, c:
            lot.face([x, haut, fin, z], SABLE if i % 2 else PIERRE, GRÈS)
            lot.face([a, b, q(i + 1, 0.0, RIVE - 0.016), q(i, 0.0, RIVE - 0.016)], SABLE, GRÈS)
        if h < 19.7:
            u = (fin - haut).normalized()
            pied = haut - u * 0.02
            poutre = pied - Y * (RIVE - h) * 0.5
            for lot in (c, o):
                lot.bloc(poutre, (1.119, RIVE - h, 2.463), OMBRE, GRÈS, equerre(u))
            for chute in (4.0, 9.0, 15.0, 20.0):
                if h < RIVE - chute:
                    o.poutre(haut - Y * chute, fin - Y * chute, 0.282, LAIT, GRÈS, 0.721)
        # Les joues s'interrompent aux deux croisements avec la traversée.
        if (x.z + 310.0) * (z.z + 310.0) > 0.0 and min(abs(x.z + 310.0), abs(z.z + 310.0)) > 2.42:
            for m in (1.103, 6.326):
                t = q(i, m, RIVE)
                garde(o, c, t, q(i + 1, m, RIVE), nombre=4)
                if i % 8 == 0:
                    disque(o, t + Y * 1.229, Y, 0.161, 0.306, CIEL, LAMPE, 9)
                    g.eclairer(t + Y * 1.413, CIEL, 6.741, 1.341)
        if abs(a.z + 310.0) > 10.0 and i % 3:
            t = q(i, -r.uniform(4.746, 13.43), EAU + 0.038)
            g.pose(FLEURS, f"Radeau{i % 3}", t, r.random() * tau, r.uniform(0.81, 1.38), 156)
        if i % 8 == 0:
            t = q(i, -23.0, EAU + 0.046)
            if abs(t.z + 310.0) > 9.0:
                for k in (0, 1, 2):
                    anneau(
                        o,
                        t + Y * (0.007 * k),
                        X,
                        Z,
                        0.878 + k * 0.451,
                        0.022,
                        FROID,
                        ÉMAIL,
                        17,
                        depart=0.176 * k,
                        fin=4.837 - 0.31 * k,
                        rayon_v=0.583 + k * 0.376,
                    )
    # Trois becs de fontaine au nord et au sud du miroir.
    for s in (-1, 1):
        for i in (-1, 0, 1):
            t = centre + Z * 54.3 * s + X * (i * 16.341)
            rayon = 2.337 if i == 0 else 1.411
            h = 5.144 if i == 0 else 3.481
            for lot in o, c:
                lot.fut(t - Y * 0.479, t + Y * h, rayon, rayon * 0.277, LAIT, GRÈS, 10)
            o.fut(t + Y * (h - 0.428), t + Y * h, rayon * 0.347, rayon, OR, LAITON, 11)
            for j in range(8):
                v = d(j * pi / 4.0)
                o.courbe(
                    [
                        t + Y * h + v * rayon,
                        t + Y * (h + 0.511) + v * rayon * 1.67,
                        t + Y * (h * 0.718) + v * rayon * 2.483,
                        t + v * rayon * 2.961,
                    ],
                    (0.063, 0.048, 0.057, 0.118),
                    CIEL,
                    ÉMAIL,
                    6,
                )
            o.boule(t + Y * (h + 0.562), (0.571,) * 3, FROID, LAMPE, 9, 5)
            g.eclairer(t + Y * (h + 0.941), FROID, 9.951, 2.014)
    g.ajouter(CLE, o, c)


def traversee(g, sol):
    o = g.lot(CLE, "Tablier")
    c = g.contact(CLE, "Tablier")
    for a, b in pairwise(pont(sol)):
        axe = Axe([a, b])
        joint(o, c, axe, 0.0, axe.fin, 2.317, CRAIE, GRÈS, 0.0, 0.287)
        n = round(axe.fin / 4.721)
        for i in range(n):
            t = p(*axe.position(axe.fin * (i + 0.5) / n))
            for s in (-1, 1):
                q = t + Z * s * 2.156
                o.bloc(q - Y * 0.086, (axe.fin / n - 0.027, 0.212, 0.296), MER, ÉMAIL)
                if min(abs(q.x + 363.0), abs(q.x + 201.0)) > 6.36:
                    u = p(*axe.rive(axe.fin * i / n, 2.214 * s))
                    v = p(*axe.rive(axe.fin * (i + 1) / n, 2.214 * s))
                    garde(o, c, u, v, nombre=4)
                    if i % 5 == 1:
                        disque(o, u + Y * 1.267, Y, 0.142, 0.286, MIEL, LAMPE, 9)
                        g.eclairer(u + Y * 1.631, MIEL, 7.867, 1.296)
                if i % 2 == 1:
                    h = hauteur(sol, q.x, q.z)
                    if q.y > h + 0.621:
                        for lot in o, c:
                            lot.fut(p(q.x, h - 0.483, q.z), q - Y * 0.211, 0.638, 0.413, SABLE, GRÈS, 8)
            for j in range(3):
                x = t + X * (j - 1) * 1.413
                o.poutre(x - Z * 1.993 + Y * 0.009, x + Z * 1.993 + Y * 0.009, 0.019, OMBRE, GRÈS, 0.044)
    g.ajouter(CLE, o, c)
