"""Clairière du sud. Les cotes d'implantation viennent de 002-v1, sites.cjs."""

from math import sin, cos, tau, hypot
from random import Random
from maillage import X, Y, Z, V, ROC, GRÈS, BOIS, LIMBE, melange
from urbus_flore import feuille


def _rocher(g, o):
    # Le bloc ponctuel de l'interlude. Couronnement irrégulier mais praticable.
    p = V((-381.0, 48.0, 8380.0))
    avant = []
    for k, (h, r, teinte) in enumerate(
        (
            (-0.26, 0.59, "594546"),
            (0.14, 0.684, "655449"),
            (0.546, 0.733, "93735d"),
            (0.61, 0.72, "e6c19a"),
            (1.34, 0.66, "84674c"),
            (1.848, 0.623, "99785a"),
            (2.0, 0.524, "c4a778"),
        )
    ):
        anneau = []
        for i in range(13):
            a = tau * i / 13.0
            v = X * cos(a) + Z * sin(a)
            anneau.append(
                p
                + v * r * (1.0 + 0.026 * cos(3 * a))
                + Y * (h + (0.0 if h >= 2 else 0.076 * cos(3 * a + 0.26 * k)))
                + 0.051 * X * sin(h * 2.7)
            )
        if k:
            for i, b in enumerate(anneau):
                pan = [avant[i - 1], anneau[i - 1], b, avant[i]]
                o.face(pan, melange(teinte, 1.0 + 0.077 * sin(i * 8.46)), ROC)
                g.appuis.face(pan)
        else:
            g.appuis.face(anneau)
        avant = anneau
    o.face(list(reversed(anneau)), "ae9a77", ROC)
    g.appuis.face(list(reversed(anneau)))


def _potager(g, o, r):
    # Le carré cultivé de quatorze mètres sur neuf, six piquets à l'extérieur.
    for j in range(6):
        x = -376.0 + 2.7 * j
        p = V((x, 48.0, 8383.0))
        for dz in (0.0, 2.0):
            q = p + Z * dz
            o.fut(q - Y * 0.175, q + Y * 0.873, 0.07, 0.058, "946639", BOIS, n=6)
        o.poutre(p + Y * 0.745, p + Y * 0.729 + Z * 2.0, 0.086, "ab7547", BOIS)
    for k in range(7):
        x = -374.0 + 2.0 * k
        o.bloc(V((x, 47.956, 8378.0)), (1.391, 0.261, 8.39), "6d432e", GRÈS)
        for cote in (-1, 1):
            o.bloc(
                V((x + 0.716 * cote, 48.062, 8378.0)),
                (0.078, 0.173, 8.54),
                "9d623a",
                BOIS,
            )
        for i in range(10):
            for cote in (-1, 1):
                p = V(
                    (
                        x + cote * 0.285 + r.uniform(-0.082, 0.082),
                        48.087,
                        8374.26 + 0.818 * i,
                    )
                )
                col = ("538645", "87ae39", "346638", "6f9231")[k % 4]
                if k % 3 == 0:
                    o.boule(
                        p + Y * 0.123,
                        (0.181, 0.177, 0.17),
                        "df923a",
                        GRÈS,
                        n=6,
                        etages=3,
                    )
                for j in range(7):
                    a = 0.82 * i + j * 2.399
                    w = X * cos(a) + Z * sin(a)
                    feuille(
                        o,
                        p,
                        p + w * r.uniform(0.145, 0.363) + Y * r.uniform(0.105, 0.373),
                        w.cross(Y) * r.uniform(0.068, 0.116),
                        melange(col, r.uniform(0.81, 1.35)),
                        LIMBE,
                    )
                if k in (1, 5):
                    o.fut(p, p + Y * 0.547, 0.027, 0.014, "5a763a", LIMBE, n=5)
                    o.boule(
                        p + Y * 0.56,
                        (0.053, 0.083, 0.05),
                        "bf5134",
                        LIMBE,
                        n=6,
                        etages=3,
                    )


def _source(g, o, r):
    from craie_blender import _couronne

    eau = g.lot("SourceMesa", "Jardin")
    p = V((-426.0, 48.154, 8355.0))
    u = X * cos(0.17) + Z * sin(0.17)
    v = Z * cos(0.17) - X * sin(0.17)
    bord = []
    for i in range(79):
        a = tau * i / 79.0
        bord.append(
            (u * (9.3 * cos(a)) + v * (6.4 * sin(a)))
            * (1.0 + 0.026 * sin(7.0 * a) + 0.034 * cos(5.0 * a))
        )
    base = [p + q * 1.168 - Y * 0.278 for q in bord]
    for f, h, col in [
        (1.076, 0.007, "73774b"),
        (0.969, 0.043, "b39966"),
        (0.938, 0.034, "eed49f"),
        (0.916, -0.082, "84a997"),
        (0.871, -0.277, "468c83"),
    ]:
        ligne = [
            p + q * f + Y * (h + 0.023 * sin(i * 1.12)) for i, q in enumerate(bord)
        ]
        _couronne(g, o, base, ligne, col)
        base = ligne
    for i, b in enumerate(bord):
        eau.face(
            [p, p + b * 0.944, p + bord[i - 1] * 0.944],
            "7bceb6",
            LIMBE,
            uv=[(0.5, 0.5), (0.992, 0.99), (0.993, 0.987)],
        )
        if i % 7 not in (2, 4):
            continue
        if b.z < -2.0 and b.x < 1.0:
            continue
        for j in range(12):
            q = p - Y * 0.19 + b * r.uniform(1.04, 1.18)
            d = q + V(
                (
                    r.uniform(-0.15, 0.15),
                    r.uniform(0.24, 0.773),
                    r.uniform(-0.224, 0.224),
                )
            )
            feuille(o, q, d, X * 0.024, r.choice(("59843c", "829644", "568048")), LIMBE)
            if j == 4:
                o.fut(d, d + Y * 0.184, 0.022, 0.028, "7e4734", BOIS, n=6)


def _ecrin(g, o, r):
    from voute_002 import _faille as _lame

    for i in range(144):
        a = tau * i / 144.0
        u = 2.0 * sin(9 * a) + 3.45 * cos(5 * a) + r.uniform(-1.0, 1.0)
        x, z = -400.0 + (84.0 + u) * cos(a), 8360.0 + (77.0 + u) * sin(a)
        # La trouée au nord-ouest repose sur la vraie galerie et sa voûte.
        if x < -420.0 and z < 8344.0 and g.carte.mesure(x, z, g.carte.v) < 13.7:
            continue
        if not i % 2:
            _lame(
                g,
                o,
                r,
                x + 3.0 * cos(a),
                z + 4.0 * sin(a),
                r.uniform(4.55, 7.8),
                r.uniform(4.02, 6.17),
                r.uniform(4.8, 11.86),
                a + tau * 0.25,
            )
        _lame(
            g,
            o,
            r,
            x,
            z,
            r.uniform(3.128, 7.1),
            r.uniform(3.61, 4.876),
            r.uniform(2.4, 9.36),
            a + tau * 0.25,
        )
    # Les contreforts atteignent le pied de la couronne. Interrompre
    # plusieurs fois les fronts de grès pour ouvrir le tapis de fleurs.
    for j in range(91):
        a = j * tau / 91
        t = 4.3 * sin(7.0 * a) + 3.6 * cos(9.0 * a)
        if t < -4.0 or 3.32 < a < 4.17:
            continue
        x, z = -400.0 + (73.0 - t) * cos(a), 8360.0 + (67.0 - t) * sin(a)
        if g.carte.mesure(x, z, g.carte.v) < 9.7:
            continue
        _lame(
            g,
            o,
            r,
            x,
            z,
            a + tau * 0.25,
            r.uniform(4.2, 9.2),
            r.uniform(4.46, 7.23),
            r.uniform(2.46, 7.13),
        )
        for _ in range(5):
            q = g.sol(
                x - r.uniform(6.0, 11.0) * cos(a),
                z - r.uniform(6.0, 11.0) * sin(a),
                -0.19,
            )
            o.boule(
                q,
                (1.323, 0.893, 1.025),
                r.choice(("63792b", "82942e", "567131")),
                LIMBE,
                7,
                4,
                0.26,
            )
    for i in range(390):
        a = r.random() * tau
        d = r.uniform(41.8, 70.0)
        x, z = -400.0 + cos(a) * d, 8360.0 + sin(a) * d
        for j in range(12):
            u, v = x + r.gauss(0.0, 1.52), z + r.gauss(0.0, 1.65)
            if (
                g.carte.mesure(u, v, g.carte.v) < 2.64
                or (abs(u + 368.0) < 10.0 and abs(v - 8378.0) < 10.0)
                or (u < -431.0 and v < 8348.0)
            ):
                continue
            g.poser(
                r.choice(
                    ("HerbesLupin1", "Herbes4", "Herbes0", "Herbes6", "HerbesFolles")
                ),
                g.sol(u, v, -0.048),
                a + j * 2.39,
                r.uniform(0.547, 1.211),
            )
    for j in range(1711):
        a = r.random() * tau
        d = r.uniform(6.0, 41.0)
        x, z = -400.0 + cos(a) * d, 8360.0 + sin(a) * d
        if (
            g.carte.mesure(x, z, g.carte.v) < 1.86
            or (abs(x + 372.0) < 13.0 and 8358.0 < z < 8387.0)
            or hypot(x + 426.0, z - 8355.0) < 13.6
            or (x < -430.0 and z < 8352.0)
        ):
            continue
        g.poser(
            r.choice(("Herbes0", "HerbesFolles", "Herbes6")),
            g.sol(x, z, -0.052),
            a,
            r.uniform(0.481, 0.901),
        )


def installer(g):
    import maisonnette_jardin

    r = Random(235564)
    o = g.lot("SousLesFeuilles", "Jardin")
    _rocher(g, o)
    _potager(g, o, r)
    _source(g, o, r)
    _ecrin(g, g.lot("EcrinDeLaMesa", "Jardin"), r)
    # Au seuil, sous la couronne de l'arbre et entre les planches de culture.
    from voute_002 import _feuillage

    for i in range(156):
        x, z = r.uniform(-449.0, -352.0), r.uniform(8328.0, 8387.0)
        if g.carte.mesure(x, z, g.carte.v) < 2.64 or (x < -436 and z < 8348.0):
            continue
        if abs(x + 371.0) < 9 and 8358.0 < z < 8385.0:
            continue
        if hypot((x + 426.0) / 11.0, (z - 8355.0) / 8.0) < 1.27:
            continue
        for j in range(27):
            u, v = x + r.gauss(0.0, 0.98), z + r.gauss(0.0, 0.92)
            if g.carte.mesure(u, v, g.carte.v) < 1.76:
                continue
            if abs(u + 371.0) < 7.7 and 8358.0 < v < 8385.0:
                continue
            g.poser(
                r.choice(("HerbesLupin1", "Herbes6", "Herbes0", "HerbesFolles")),
                g.sol(u, v, -0.042),
                r.random() * tau,
                r.uniform(0.36, 1.11),
            )
    for j in range(53):
        a = j * tau / 53
        if 3.67 < a < 4.83:
            continue
        p = g.sol(-426 + 10.14 * cos(a), 8355 + 7.13 * sin(a), -0.112)
        o.boule(
            p,
            (r.uniform(0.35, 0.76), r.uniform(0.19, 0.62), r.uniform(0.38, 0.67)),
            r.choice(("737046", "9b805f", "5b634c", "9a805c")),
            ROC,
            7,
            3,
            0.18,
        )
        if j % 3 == 0:
            _feuillage(o, r, p, r.uniform(0.74, 1.49))
    maisonnette_jardin.installer(g)
    # Le tapis tissé de l'abri laisse libre le seuil de la porte ouest.
    q = V((-374.33, 48.032, 8364.0))
    o.bloc(q, (2.27, 0.011, 1.56), "386159", BOIS)
    for i in range(27):
        p = q + X * ((i - 13) * 0.083) + Y * 0.007
        for s in (-1, 1):
            o.bloc(
                p + Z * (0.652 * s),
                (0.068, 0.005, 0.14),
                "e1b155" if i % 2 == 0 else "9b4838",
                BOIS,
            )
            o.bloc(
                p + Z * ((0.184 + 0.156 * cos(i * 0.813)) * s),
                (0.083, 0.005, 0.089),
                "da9b52",
                BOIS,
            )
