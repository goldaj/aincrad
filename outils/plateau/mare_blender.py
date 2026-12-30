"""Décor original de la Mare des racines et de la trouée des roseaux du 002."""

from math import cos, sin, tau, hypot
from random import Random

from maillage import X, Y, Z, V, LIMBE, PETALE, TRONC, ROC, melange
from mare_plan import EAU, rive
from urbus_flore import feuille
import ponton_002


def _eau(g):
    # La lèvre extérieure est sous la terre. Les joncs et les lattes peuvent
    # traverser la surface sans imposer de bord vertical à la berge.
    o = g.lot("MareSurface", "Mare")
    centre = V((3470.0, EAU, 7050.0))

    def point(a):
        u, v = rive(a, 1.121)
        return V((u, EAU, v))

    for j in range(198):
        o.face([centre, point(tau * (j + 1) / 198), point(tau * j / 198)], "64ada2")


def _lotus(o, q, r):
    for k in range(11):
        a = k * tau / 11
        d = X * cos(a) + Z * sin(a)
        u = Y.cross(d)
        w = r.uniform(0.066, 0.099)
        b = q + d * r.uniform(0.145, 0.245) + Y * r.uniform(0.084, 0.164)
        feuille(o, q, b, u * w, "f9d4c7" if k % 3 else "fff4e6", PETALE)
        if k % 2:
            feuille(o, q, b - d * 0.105 + Y * 0.099, u * w * 0.89, "fca6b7", PETALE)
    o.boule(q + Y * 0.111, (0.078, 0.081, 0.078), "eed783", PETALE, 8, 4)


def _feuilles(g, r):
    o = g.lot("MareNenuphars", "Mare")
    semis = []
    # 47 colonies comme sur le dessin de site, densités et fleurs de l'atelier.
    for j in range(47):
        a = j * tau / 47 + r.uniform(-0.041, 0.041)
        p = V((3470.0 + 75 * cos(a), EAU + 0.039, 7050.0 + 48 * sin(a)))
        for k in range(15):
            b = r.random() * tau
            q = (
                p
                + X * (cos(b) * r.uniform(0.1, 4.6))
                + Z * (sin(b) * r.uniform(0.1, 3.8))
            )
            t = r.uniform(0.28, 0.77)
            if g.carte.mesure(q.x, q.z) > EAU - 0.06 or any(
                (q - w).length_squared < (t + largeur) ** 2 for w, largeur in semis
            ):
                continue
            semis.append((q, t))
            couleur = r.choice(["698737", "53753d", "85a742", "608f50", "9ea34f"])

            def pointe(angle):
                return (
                    q
                    + (X * cos(angle) + Z * sin(angle))
                    * (t * (1.0 + 0.037 * sin(3 * angle)))
                    + Y * (0.013 + 0.011 * sin(4 * angle))
                )

            for n in range(11):
                u = b + n * 0.539
                o.face(
                    [q, pointe(u + 0.539), pointe(u)],
                    melange(couleur, 1 + 0.059 * sin(n)),
                    LIMBE,
                )
            if k == 0 or k == 4 and j % 2 == 0:
                _lotus(o, q, r)


def _tige(o, p, a, h, r, longue):
    debut = len(o.sommets)
    d = X * cos(a) + Z * sin(a)
    c = Y.cross(d)
    f = h * (0.122 if longue else 0.183)
    base = r.choice(["718435", "929a49", "6b944d", "73954b"])
    q = p + Y * h * 0.69 + d * f * 0.421
    bout = p + Y * h + d * f
    # Chaque bouquet garde une silhouette pleine même vu de profil.
    e = 0.009 * h if longue else 0.014
    for u in (c, d):
        o.face([p - u * e, p + u * e, q + u * e * 0.49, q - u * e * 0.49], base, LIMBE)
        o.face(
            [
                q - u * e * 0.49,
                q + u * e * 0.49,
                bout + u * e * 0.19,
                bout - u * e * 0.19,
            ],
            "c2b766",
            LIMBE,
        )
    for k in range(4 if longue else 2):
        j = a + 2.301 * k
        u = X * cos(j) + Z * sin(j)
        b = p.lerp(q, 0.197 + 0.18 * k)
        feuille(
            o,
            b,
            b + u * r.uniform(0.15, 0.32) * h + Y * h * r.uniform(0.194, 0.355),
            Y.cross(u) * r.uniform(0.029, 0.073) * h,
            base,
        )
    if longue:
        for i in range(5):
            n = X * cos(a + 2.4 * i) + Z * sin(a + 2.4 * i)
            b = q.lerp(bout, 0.72 + 0.047 * i)
            feuille(
                o,
                b,
                b + Y * h * (0.134 + 0.011 * i) + n * h * 0.053,
                Y.cross(n) * h * 0.027,
                r.choice(["ffe3a2", "eab765", "e8d59b", "f2dcab"]),
                PETALE,
            )
    else:
        o.fut(bout - Y * 0.071, bout + Y * 0.106, 0.037, 0.026, "90482c", PETALE, 5)

    # Poids de flexion relatif au pied dans la seconde coordonnée d'UV2.
    for i in range(debut, len(o.sommets)):
        hauteur = max(0.0, o.sommets[i][2] - p.y)
        o.uv2[i] = (o.uv2[i][0], 1.0 - min(1.0, (hauteur / 4.5) ** 1.72))


def _roseaux(g, r):
    o = g.lot("MareRoseaux", "Mare")
    for j in range(72):
        x = r.uniform(2924, 2973)
        z = r.uniform(7343, 7358) + 1.21 * sin(0.72 * x)
        if hypot(x - 2950.0, z - 7353.0) < 4.0:
            continue
        for i in range(14):
            p = g.sol(x + r.uniform(-1.6, 1.6), z + r.uniform(-1.6, 1.6), -0.095)
            _tige(o, p, r.random() * tau, r.uniform(1.94, 3.91), r, True)
    # Deux bouquets plus petits au droit de la piste et un bord irrégulier.
    for j in range(24):
        x, z = r.choice([(2943.0, 7365.0), (2967.0, 7364.0), (2930.0, 7362.0)])
        for i in range(4):
            p = g.sol(x + r.uniform(-4.83, 4.27), z + r.uniform(-4.0, 3.0), -0.077)
            _tige(o, p, r.random() * tau, r.uniform(0.812, 2.38), r, True)
    # Rappels sur le bord, en ménageant la vue vers le couchant depuis le platelage.
    o = g.lot("MareMassette", "Mare")
    for j in range(73):
        a = r.uniform(1.49, 5.81)
        for i in range(12):
            x, z = rive(a + r.uniform(-0.019, 0.019), r.uniform(0.956, 1.023))
            _tige(
                o, g.sol(x, z, -0.11), r.random() * tau, r.uniform(1.01, 2.18), r, False
            )


def _racines(g, r):
    # L'élargissement du collet suit chaque position de tronc retenue sur le site.
    o = g.lot("MareSouches", "Mare")
    for x, z, d in g.carte.arbres_mare:
        if min(hypot(x - u, z - v) for u, v, *_ in ponton_002.RACCORDS) < 5.2:
            continue
        p = g.sol(x, z)
        e = min(1.81, max(0.61, d * 0.138))
        a = r.random() * tau
        for k in range(6):
            t = a + tau * k / 6 + r.uniform(-0.17, 0.17)
            u = X * cos(t) + Z * sin(t)
            v = Y.cross(u)
            ligne = [p + Y * e * r.uniform(0.46, 1.06)]
            for j in range(1, 6):
                b = p + u * e * (0.155 * j**1.59) + v * r.uniform(-0.18, 0.18)
                ligne.append(g.sol(b.x, b.z, (0.34 / (j * j) - 0.035) * e))
            o.courbe(
                ligne,
                [w * e for w in (0.191, 0.221, 0.154, 0.092, 0.055, 0.014)],
                r.choice(["594130", "71563a", "86623a"]),
                TRONC,
                5,
            )
    for k in range(290):
        t = r.uniform(1.56, 5.73)
        x, z = rive(t, r.uniform(0.953, 1.067))
        p = g.sol(x, z, -0.026)
        w = r.uniform(0.085, 0.59)
        o.boule(
            p,
            (w, w * 0.46, w * r.uniform(0.49, 0.95)),
            r.choice(["867f72", "ada783", "937958", "768366"]),
            ROC,
            7,
            3,
        )


def installer(g):
    ponton_002.installer(g)
    _eau(g)
    _feuilles(g, Random(3131))
    # Feuilles visibles à hauteur du platelage, dans les vides entre les pilotis.
    o = g.lot("MareNenuphars", "Mare")
    r = Random(7081)
    for k in range(13):
        a = 0.03 + 0.088 * k
        for i in range(9):
            b = a + r.uniform(-0.031, 0.031)
            d = r.uniform(3.1, 7.8)
            q = V(
                (
                    3470.0 + (91.0 - d) * cos(b),
                    EAU + 0.046 + 0.003 * i,
                    7050.0 + (63.0 - d) * sin(b),
                )
            )
            if g.carte.mesure(q.x, q.z) > EAU - 0.042:
                continue
            t = r.uniform(0.184, 0.48)

            def pointe(angle):
                return q + (X * cos(angle) + Z * sin(angle)) * t + Y * 0.037

            for n in range(12):
                u = b + n * 0.496
                o.face(
                    [q, pointe(u + 0.496), pointe(u)],
                    melange("88a544", 0.8 + 0.25 * sin(n)),
                    LIMBE,
                )
            if i in (0, 5):
                _lotus(o, q, r)
    _roseaux(g, Random(3403))
    _racines(g, Random(2470))


def plantations(g):
    """Réutiliser les touffes et les ombelles déjà gérées par la portée des herbes."""
    import numpy as np
    from mare_plan import ecart

    r = Random(550377)
    q = g.carte
    semis = []
    # Éviter la répétition de bouquets à intervalles égaux sur l’anneau.
    for j in range(72):
        t = tau * j / 72
        for i in range(56 if j % 5 else 18):
            a = t + r.uniform(-0.054, 0.054)
            f = 1.018 + 0.107 * abs(sin(t * 4.0)) + 0.042 * sin(3.0 * t)
            x, z = rive(a, r.uniform(f - 0.049, f + 0.124))
            semis.append((x, z))
    for j in range(1176):
        a = tau * r.random()
        x, z = (
            2950 + r.uniform(1.0, 34.0) * cos(a),
            7352 + r.uniform(3.0, 21.0) * sin(a),
        )
        semis.append((x, z))
    x, z = np.array(semis).T
    libre = np.full(len(x), 1.0e6)
    for ligne in [*g.plan["mare"]["sentes"].values(), g.plan["mare"]["ponton"]]:
        libre = np.minimum(libre, ecart(x, z, ligne))
    for i, (x, z) in enumerate(semis):
        if libre[i] < 2.1 or q.mesure(x, z, q.v) < 2.78 or q.mesure(x, z) < 0.522:
            continue
        j = int(6.7 * sin(x * 0.089 + z * 0.051) + 3.0 * cos(z * 0.32))
        nom = (
            "HerbesLupin" + str(i % 2)
            if j == 2
            else (
                "HerbesRonces"
                if j < 0
                else ("HerbesFougeres" if j > 4 else "HerbesFolles")
            )
        )
        g.poser(nom, g.sol(x, z, -0.052), r.uniform(0.0, tau), r.uniform(0.58, 1.43))
    for a, b, c in q.pistes["bambou"][22:]:
        for j in range(r.randrange(4, 17)):
            x, z = a + r.uniform(-9.8, 9.8), b + r.uniform(-8.8, 8.8)
            if (
                q.mesure(x, z, q.v) < 2.94
                or 2946 < x < 2969
                and z < 7384
                or 3490 < x < 3515
                and z < 7206
            ):
                continue
            nom = r.choice(["HerbesFougeres", "HerbesFolles", "GresEclats1"])
            g.poser(
                nom, g.sol(x, z, -0.057), r.uniform(0.0, tau), r.uniform(0.74, 1.53)
            )
