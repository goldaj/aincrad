"""Graminées, digitales, fleurs de sous-bois et arbres à bois d'œuvre."""

from math import sin, cos
from random import Random

from fabrique_blender import (
    X,
    Y,
    Z,
    point as p,
    radial as d,
    corolle,
    feuille,
    melange,
    TRONC,
    LIMBE,
    ROC,
)
from karluin_verger import brassee

ARBRES = "futaie_pres"
HERBES = "brins_pres"
PIERRES = "mousses_pres"
COULEURS = ("f9f1d0", "e4a032", "7ca2ef", "bf5b57", "b88abb", "f3cd68")
ORIGINE = p(0.0, 0.0, 0.0)


def futaie(g, k):
    nom = f"OrmeDesCroisees{k}"
    o = g.lot(ARBRES, nom, modele=True)
    c = g.contact(ARBRES, nom)
    r = Random(38371 + 317 * k)
    teintes = (
        ("4e7e56", "527a45", "659354"),
        ("3c684b", "669452", "7eaa54"),
        ("6f9953", "8fab51", "88a355"),
        ("83984d", "a6b75f", "9da357"),
    )[k]
    ecorce = ("645039", "d4c6a9", "513c30", "857763")[k]
    h, largeur, port = [(11.9, 0.45, 3.8), (14.6, 0.33, 2.1), (8.2, 0.54, 3.6), (10.0, 0.32, 2.65)][k]
    tronc = [
        -Y * 0.728,
        Y * 0.29,
        Y * h * 0.351 + X * 0.069,
        Y * h * 0.593 + X * 0.376 + Z * 0.19,
        Y * h * 0.8 - X * 0.317,
        Y * h,
    ]
    o.courbe(tronc, [largeur * i for i in (1.57, 1.21, 0.93, 0.764, 0.545, 0.08)], ecorce, TRONC, 10)
    c.fut(tronc[0], tronc[2], largeur * 1.094, largeur * 0.91, ecorce, TRONC, 8)
    for i in range(8):
        u = d(i * 0.785 + r.uniform(-0.17, 0.17))
        o.courbe(
            [
                Y * 0.91 + u * largeur * 0.78,
                u * largeur * 1.43 + Y * 0.23,
                u * largeur * r.uniform(2.4, 3.7) - Y * 0.14,
            ],
            [0.088, 0.19, 0.038],
            melange(ecorce, 1.04),
            TRONC,
            6,
        )
    if k == 1:
        for i in range(13):
            q = Y * (0.29 + i * 0.337) + X * 0.037 + d(i * 1.81) * largeur * 1.01
            v = Y.cross(d(i * 1.81))
            o.poutre(q - v * 0.147, q + v * 0.083 + Y * 0.026, 0.057, "645445", TRONC)
    for i in range(11):
        u = d(i * 2.39 + k)
        s = i / 11
        a = (
            tronc[2].lerp(tronc[3], min(1.0, s * 1.67))
            if s < 0.6
            else tronc[3].lerp(tronc[4], (s - 0.6) * 2.5)
        )
        b = a + u * (port * (1.06 - 0.51 * s)) + Y * h * r.uniform(0.099, 0.236)
        m = a.lerp(b, 0.55) + u.cross(Y) * r.uniform(-0.34, 0.34)
        o.courbe([a, m, b], [0.149 - s * 0.065, 0.096 - s * 0.029, 0.032], ecorce, TRONC, 6)
        o.fut(m, b - u.cross(Y) * 0.993, 0.06, 0.018, ecorce, TRONC, 5)
        brassee(o, b, port * 0.618 + 0.426, teintes, r, h=0.63, nb=13)
    brassee(o, tronc[-1], port * 0.635 + 0.323, teintes, r, h=0.75, nb=18)
    g.ajouter(ARBRES, o, c)


def bouquet(g, i):
    o = g.lot(HERBES, f"StellairePres{i}", modele=True)
    r = Random(468 + i)
    for k in range(28):
        u = d(2.3999 * k)
        v = u.cross(Y)
        q = u * r.uniform(0.02, 0.814) - Y * 0.12
        haut = r.uniform(0.287, 0.634) * (1.36 if i == 4 else 0.94)
        lame = v * r.uniform(0.021, 0.062)
        ton = r.choice(("76974a", "adc557", "a3a43c", "728747", "81a854"))
        o.face(
            [q - lame, q + lame, q + u * 0.104 + Y * haut],
            ton,
            LIMBE,
            vent=14.0,
            tons=[melange(ton, 0.58), melange(ton, 0.75), melange(ton, 1.34)],
        )
    for k in range(4):
        u = d(2.3999 * k + i)
        v = u.cross(Y)
        q = u * r.uniform(0.129, 0.55) - Y * 0.104
        haut = q + Y * r.uniform(0.467, 0.812) + u * 0.129
        o.fut(q, haut, 0.014, 0.006, "659042", LIMBE, 4)
        feuille(o, q.lerp(haut, 0.34), u * 0.167 + Y * 0.106, v * 0.053, "749844")
        if i in (0, 1, 2, 3):
            corolle(o, haut, u + Y * 0.611, v, r.uniform(0.066, 0.095), COULEURS[i], nb=5 + i % 2)
        elif i == 4:
            for j in range(5):
                a = haut - Y * (j * 0.052)
                o.fut(
                    a,
                    a + d(j * 2.39) * 0.071 - Y * 0.021,
                    0.017,
                    0.041,
                    melange(COULEURS[i], 1.0 - j * 0.09),
                    LIMBE,
                    5,
                )
        else:
            o.fut(haut - Y * 0.124, haut + Y * 0.088 + u * 0.047, 0.034, 0.01, COULEURS[5], LIMBE, 6)
    g.ajouter(HERBES, o)


def banque(g):
    for i in range(4):
        futaie(g, i)
    for i in range(6):
        bouquet(g, i)
    for i in range(3):
        o = g.lot(PIERRES, f"RoncierPres{i}", modele=True)
        for k in range(4):
            q = d(k * 2.4 + i) * 0.571
            o.boule(
                q - Y * 0.057,
                (0.376, 0.318 + 0.114 * sin(k * 2.0 + i), 0.523),
                ("b6a486", "8f8878", "a79e84")[i],
                ROC,
                6,
                3,
            )
            for j in range(5):
                u = d(2.3999 * j + k)
                feuille(
                    o,
                    q + Y * 0.117,
                    u * 0.43 + Y * (0.377 + 0.211 * sin(j * 1.7)),
                    u.cross(Y) * 0.123,
                    ("618137", "879f48", "699051")[i],
                )
        g.ajouter(PIERRES, o)


def semis(g, k, espace):
    r = Random(61133 + k)

    def flux(x, z):
        if k == 5:
            return 0.91
        if k == 6:
            return 0.88 if x < 0 else 0.19
        if k == 7:
            return 0.42
        return 0.54 + 0.41 * cos(0.062 * x - 0.081 * z)

    if k in (0, 5, 6, 7):
        densite = {0: 25, 5: 176, 6: 29, 7: 21}[k]
        for j, (q, a, e) in enumerate(
            espace.semer(1, densite, 3.04, 13.0 if k == 5 else 33.0, espace.R - 8.0, flux)
        ):
            i = r.choice((1, 1, 3, 2) if k == 7 else (0, 1, 2, 3))
            g.pose(ARBRES, f"OrmeDesCroisees{i}", p(*q), a, e)
    if k != 3:
        for q, a, e in espace.semer(2, 32, 1.21, 6.0, espace.R - 6.0, flux):
            g.pose(PIERRES, f"RoncierPres{r.randrange(3)}", p(*q), a, e, 137)

    # Des nappes irrégulières et des brins serrés le long des bifurcations.
    def vagues(x, z):
        return 0.43 + 0.357 * sin(x * 0.436 + cos(z * 0.31) * 3.0) + 0.31 * cos(0.337 * z)

    for suite, n, a, b in [(3, 91, 2.0, 23.0), (4, 187, 18.0, espace.R - 2.0)]:
        for q, angle, e in espace.semer(suite, n, 0.892, a, b, vagues):
            i = (int(q[0] * 0.217 + 3.0 * sin(q[2] * 0.196)) + r.choice((0, 0, 0, 1, 2))) % 6
            g.pose(HERBES, f"StellairePres{i}", p(*q) - Y * 0.026, angle, e, 91)
