"""Boucle de Marome. Le lit de la faille est distinct des deux voies hautes."""

from urbus_flore import feuille
from math import cos, sin, tau, sqrt
from random import Random
from maillage import CHAUME, X, Y, Z, V, ROC, GRÈS, BOIS, PETALE, melange

ORIGINE = V((-830.0, 0.0, 1130.0))
N = (X + Z) / sqrt(2.0)
U = (Z - X) / sqrt(2.0)


def _rampe(a):
    t = min(1.0, max(0.0, a))
    return t * t * (3.0 - 2.0 * t)


def _axe(v):
    u = 44.0 * _rampe((v - 250.0) / 240.0) - 29.8578644 * _rampe(
        (v - 576.0) / 60.396103
    )
    return ORIGINE + N * v + U * u


def _lit(g):
    lit = []
    for v in [*range(-96, 636, 3), 636.396103]:
        p = _axe(v)
        lit.append([round(p.x, 4), round(p.z, 4), round(g.carte.mesure(p.x, p.z), 4)])
    assert abs(lit[-1][0] + 390) < 0.01 and abs(lit[-1][1] - 1590) < 0.01
    g.plan["faille"]["lit"] = lit
    # Une succession de coupes de grès, dont la hauteur s'amenuise
    # avec la remontée. Les rives restent du côté du talus.
    r = Random(565621)
    for s in [-1, 1]:
        avant = None
        for i in range(264):
            v = 184.46 + i * 1.481
            nom = f"GresSud_Remontee{1 if s == 1 else 0}_{i // 66}"
            o = g.lot(nom, "Faille")
            m = _axe(v)
            base = g.carte.mesure(m.x, m.z)
            usure = 1.0 - _rampe((v - 474.0) / 101.0)
            hauteur = base + max(0.17, 6.17 - base) * usure
            ondulation = (
                0.68 * sin(v * 0.43 + s)
                + 0.59 * sin(v * 0.16)
                + 0.34 * sin(v * 0.076 + s)
            )
            t = r.uniform(-0.234, 0.29)
            ligne = []
            for j, (e, h, ton) in enumerate(
                [
                    (7.51, -0.167, "533922"),
                    (8.36, 0.063, "865539"),
                    (8.98, 0.241, "9d6746"),
                    (9.13, 0.253, "7b492d"),
                    (9.849, 0.337, "81543a"),
                    (9.169, 0.398, "a0764f"),
                    (9.394, 0.706, "b48357"),
                    (9.919, 0.773, "915e38"),
                    (10.876, 0.808, "ab7951"),
                    (10.312, 0.892, "cc985f"),
                    (11.781, 1.012, "bc8656"),
                    (14.98, 1.039, "b69564"),
                    (19.45, 0.938, "91734e"),
                ]
            ):
                d = e + ondulation + 0.46 * cos(v * 0.212 + j * 0.24) + t
                q = m + s * U * d + N * (0.207 * sin(0.654 * v + j * 0.48))
                q.y = (
                    base
                    + (hauteur - base) * h
                    + usure
                    * (
                        0.327 * sin(v * 0.339 + j * 0.17)
                        + 0.086 * cos(v * 0.824 + j * 0.24)
                    )
                )
                # À la sortie, le grès se fragmente puis s'enfonce dans
                # le talus. Aucun bord horizontal suspendu dans le vide.
                if v > 473.0:
                    recul = _rampe(
                        (v - 473.0 + s * 8.15 + 3.9 * sin(0.21 * v + j * 0.34)) / 67.0
                    )
                    q.y -= recul * (1.391 + 0.21 * j + 0.52 * cos(v * 0.181 + s))
                if j == 0:
                    q.y = min(base - 0.39, q.y)
                if j == 12:
                    q.y = min(q.y, g.carte.mesure(q.x, q.z) - 0.26)
                ligne.append(q)
                if not avant or not j:
                    continue
                points = [avant[j - 1], avant[j], q, ligne[j - 1]]
                if s < 0:
                    points.reverse()
                o.face(points, melange(ton, 1.0 + t * 0.439), ROC)
                g.appuis.face(points)
            avant = ligne
            for j in range(9):
                q = m + U * s * r.uniform(2.35, 8.94) + N * r.uniform(-0.913, 0.842)
                e = r.uniform(0.063, 0.547)
                sol = g.sol(q.x, q.z, -0.047)
                if j < 2 and sin(0.166 * v + s) > 0.47:
                    g.poser(
                        "HerbesFolles" if j else "HerbesLupin0",
                        sol,
                        r.uniform(0, tau),
                        r.uniform(0.31, 1.178),
                    )
                elif j < 7:
                    g.poser(
                        "GresEclats" + str(j % 3), sol, r.uniform(0, tau), 0.329 + e
                    )
                elif e > 0.316 and abs((q - m).dot(U)) > 4.22:
                    o.boule(
                        sol,
                        (e, 0.711 * e, 0.88 * e),
                        r.choice(["976e49", "826043", "6c5133"]),
                        ROC,
                        7,
                        3,
                        0.18,
                    )
                    g.appuis.boule(
                        sol, (e, 0.711 * e, 0.88 * e), "ffffff", n=5, etages=3, nuance=0
                    )


def _pierre(g):
    # Les joints interrompent la couronne claire de la V1. La dalle
    # centrale affleure dans l'herbe à plus de trois mètres de l'axe.
    o = g.lot("PatureSud_PierreRonde", "Relais")
    r = Random(8773)
    p = g.sol(895, 2516)
    for i in range(16):
        debut = i * tau / 16 + 0.009
        fin = (i + 1) * tau / 16 - 0.009
        contour = []
        for a, d in [
            (debut, 1.369),
            (debut, 2.788),
            ((debut + fin) * 0.5, 2.821),
            (fin, 2.788),
            (fin, 1.369),
        ]:
            v = p + X * (cos(a) * d) + Z * (sin(a) * d)
            q = g.sol(v.x, v.z, 0.049 + 0.007 * cos(3 * a) + 0.011 * sin(7 * a))
            contour.append(q)
        o.face(contour, r.choice(["dfc893", "f5d798", "d1b582", "f0d7a4"]), GRÈS)
        g.appuis.face(contour)
        for j, q in enumerate(contour):
            v = contour[j - 1]
            o.face([v, q, q - Y * 0.246, v - Y * 0.246], "ad8354", ROC)
    o.fut(p - Y * 0.22, p + Y * 0.066, 1.366, 1.333, "eed399", GRÈS, 28)
    g.appuis.fut(p - Y * 0.18, p + Y * 0.064, 1.359, 1.333, "ffffff", n=28)
    for i in range(317):
        a = r.uniform(0, tau)
        q = p + (X * cos(a) + Z * sin(a)) * r.uniform(2.857, 6.46)
        if g.carte.mesure(q.x, q.z, g.carte.v) < 2.577:
            continue
        g.poser(
            r.choice(["HerbesFolles", "HerbesLupin1", "Herbes5", "GresEclats1"]),
            g.sol(q.x, q.z, -0.018),
            a,
            r.uniform(0.36, 1.191),
        )


def _tamaris(g):
    o = g.lot("PatureSud_Tamaris", "Relais")
    r = Random(708151)
    for i, (dx, dz, e) in enumerate(
        [
            (0, 0, 1.05),
            (-3.46, -5.22, 0.917),
            (2.18, 1.254, 0.619),
            (8.64, -0.478, 0.68),
            (-4.12, -6.966, 0.52),
        ]
    ):
        p = g.sol(-720 + dx, 1680 + dz, -0.129)
        for j in range(7):
            a = tau * (j / 7 + 0.106 * i) + r.uniform(-0.289, 0.272)
            u = X * cos(a) + Z * sin(a)
            n = Z * cos(a) - X * sin(a)
            m = p + Y * r.uniform(0.713, 1.41) * e + u * r.uniform(0.116, 0.712) * e
            o.fut(p, m, 0.127 * e, 0.058 * e, "674234", BOIS, 7)
            g.appuis.fut(p, m, 0.115 * e, 0.051 * e, "ffffff", n=6)
            for k in range(3):
                q = (
                    m
                    + u * r.uniform(0.337, 1.511) * e
                    + Y * r.uniform(0.43, 1.576) * e
                    + n * (k - 1) * 0.49 * e
                )
                o.fut(m, q, 0.067 * e, 0.029 * e, "82523a", BOIS, 6)
                for _ in range(8):
                    b = (
                        q
                        + n * r.uniform(-0.644, 0.627) * e
                        + u * r.uniform(0.137, 0.893) * e
                        + Y * r.uniform(-0.319, 0.577) * e
                    )
                    o.fut(q, b, 0.021 * e, 0.008 * e, "5c633c", BOIS, 5)
                    # Port souple et retombant, rameaux fins et panicules
                    # roses en bout de tige, sans boules de feuillage.
                    col = r.choice(["798b51", "5a8061", "4d754e", "96ac5e", "5a935e"])
                    ton = r.choice(["ea849d", "ffa4a6", "df8f97", "e7a3a9"])
                    plume = r.random() < 0.54
                    axe = (
                        u * 0.653
                        + n * r.uniform(-0.793, 0.855)
                        + Y * r.uniform(-0.449, 0.337)
                    ).normalized()
                    pointe = b + (axe * 0.34 + Y * (0.232 if plume else -0.316)) * e
                    o.fut(b, pointe, 0.012 * e, 0.004 * e, "808649", BOIS, 4)
                    for l in range(7):
                        beta = l * 2.381 + a
                        v = u * cos(beta) + n * sin(beta)
                        cote = n * cos(beta) - u * sin(beta)
                        p0 = b.lerp(pointe, l * 0.103)
                        p1 = (
                            p0
                            + v * e * r.uniform(0.09, 0.316)
                            + Y * e * r.uniform(-0.374, 0.11)
                            + axe * 0.134 * e
                        )
                        feuille(
                            o,
                            p0,
                            p1,
                            cote * 0.059 * e,
                            melange(col, r.uniform(0.81, 1.31)),
                        )
                    if plume:
                        haut = pointe + (u * 0.093 + Y * r.uniform(0.215, 0.497)) * e
                        for l in range(5):
                            beta = l * 2.367 + a
                            v = u * cos(beta) + n * sin(beta)
                            cote = n * cos(beta) - u * sin(beta)
                            p0 = pointe.lerp(haut, 0.173 * l)
                            p1 = pointe.lerp(haut, 0.205 * l + 0.31) + v * e * (
                                0.099 - 0.012 * l
                            )
                            feuille(
                                o,
                                p0,
                                p1,
                                cote * e * (0.056 - 0.005 * l),
                                melange(ton, 1.0 + l * 0.073),
                                PETALE,
                            )
        for j in range(77):
            q = p + X * r.uniform(-3.66, 3.669) + Z * r.uniform(-3.682, 3.153)
            if g.carte.mesure(q.x, q.z, g.carte.v) < 2.357:
                continue
            g.poser(
                r.choice(
                    [
                        "HerbesFolles",
                        "Herbes5",
                        "Herbes4",
                        "HerbesFougeres",
                        "HerbesRonces",
                    ]
                ),
                g.sol(q.x, q.z, -0.041),
                r.uniform(0, tau),
                r.uniform(0.65, 1.67),
            )


def _saillies(g):
    r = Random(17063)
    # Les contreforts montent depuis les éboulis jusque dans le rebord.
    # Dégagement permanent au centre du passage et aux abords de la rampe.
    for s in (-1, 1):
        for j in range(43):
            v = r.uniform(193, 543)
            m = _axe(v)
            base = g.carte.mesure(m.x, m.z)
            h = max(0.51, 6.1 - base) * r.uniform(0.46, 1.219)
            o = g.lot(
                f"GresSud_Remontee{1 if s == 1 else 0}_{min(3, int((v - 184.0) / 97))}",
                "Faille",
            )
            q = m + U * s * r.uniform(8.514, 10.613)
            q.y = base
            if g.carte.mesure(q.x, q.z, g.carte.v) < 8.7:
                continue
            large = r.uniform(0.87, 2.81)
            epais = r.uniform(0.92, 2.982)
            precedent = []
            angle = r.uniform(0, tau)
            for k, (fraction, coeff, teinte) in enumerate(
                [
                    (-0.168, 1.21, "814a31"),
                    (0.132, 1.07, "884c36"),
                    (0.312, 0.882, "b46d41"),
                    (0.381, 0.898, "d49257"),
                    (0.402, 0.794, "7f4e3b"),
                    (0.719, 0.865, "b07456"),
                    (0.77, 0.929, "be8152"),
                    (0.933, 0.728, "c18b5f"),
                    (1.0, 0.693, "cd996a"),
                ]
            ):
                ligne = []
                for b in range(8):
                    a = b * tau / 8 + angle
                    pied = (
                        q
                        + U * (cos(a) * epais * coeff + fraction * s * 0.62)
                        + N * (sin(a) * large * coeff + 0.387 * fraction)
                    )
                    pied.y += (
                        h * fraction
                        + 0.263 * sin(a * 2.013 + angle)
                        + r.uniform(-0.041, 0.039)
                    )
                    ligne.append(pied)
                if precedent:
                    for b in range(8):
                        pts = [precedent[b - 1], precedent[b], ligne[b], ligne[b - 1]]
                        o.face(pts, melange(teinte, r.uniform(0.849, 1.131)), ROC)
                        g.appuis.face(pts)
                precedent = ligne
            o.face(ligne, "ab875a", ROC)
            g.appuis.face(ligne)
            for k in range(12):
                pied = q - U * s * r.uniform(0.68, 2.752) + N * r.uniform(-3.1, 3.2)
                sol = g.sol(pied.x, pied.z, -0.124)
                e = r.uniform(0.072, 0.945)
                o.boule(
                    sol,
                    (e, 0.688 * e, 0.911 * e),
                    r.choice(["935a38", "af7959", "a46c48"]),
                    ROC,
                    7,
                    3,
                    0.226,
                )
                if e > 0.39:
                    g.appuis.boule(
                        sol,
                        (e, 0.688 * e, 0.911 * e),
                        "ffffff",
                        n=5,
                        etages=3,
                        nuance=0,
                    )
        # Reprise de l'herbe à la lèvre, avec quelques racines apparentes.
        for i in range(196):
            v = 184.46 + i * 1.94
            m = _axe(v)
            if sin(0.219 * v + s) + cos(0.097 * v) < -0.37:
                continue
            for j in range(12):
                q = m + s * U * r.uniform(14.98, 23.551) + N * r.uniform(-2.51, 2.44)
                if g.carte.mesure(q.x, q.z, g.carte.v) < 3.658:
                    continue
                h = g.carte.mesure(q.x, q.z)
                if h < 4.2:
                    continue
                g.poser(
                    r.choice(
                        [
                            "HerbesFolles",
                            "Herbes5",
                            "HerbesRonces",
                            "HerbesLupin1",
                            "Herbes4",
                        ]
                    ),
                    g.sol(q.x, q.z, -0.062),
                    r.random() * tau,
                    r.uniform(0.51, 1.439),
                )
    # Les cairns suivent la sortie et les deux bifurcations. Aucun jalon
    # au centre du lit, même à son point le plus étroit.
    o = g.lot("PatureSud_Cairns", "Relais")
    for x, z, h in [
        (-393, 1594, 1.13),
        (-387, 1584, 1.324),
        (-216, 1805, 0.886),
        (-227, 1815, 0.551),
    ]:
        sol = g.sol(x, z, -0.157)
        p = sol
        for k in range(7):
            e = h * (0.572 - 0.052 * k)
            q = p + Y * e * 0.395
            o.boule(
                q,
                (e, e * 0.452, 0.711 * e),
                r.choice(["c79d72", "987557", "be8054", "a27850"])
                if k < 5
                else "f4d5a5",
                ROC,
                8,
                4,
                0.171,
            )
            p = q + Y * e * 0.263 + N * r.uniform(-e * 0.131, e * 0.131)
        g.appuis.fut(sol, p, 0.495 * h, 0.219 * h, "ffffff", n=7)
    for i in range(11):
        t = 536.0 + i * 8.404
        for s in [-1, 1]:
            q = _axe(t) + U * s * (3.52 + 1.153 * cos(t * 0.27))
            if g.carte.mesure(q.x, q.z, g.carte.v) < 3.2:
                continue
            for j in range(43):
                p = q + X * r.uniform(-1.513, 1.512) + Z * r.uniform(-1.547, 1.677)
                if g.carte.mesure(p.x, p.z, g.carte.v) < 2.57:
                    continue
                g.poser(
                    r.choice(
                        ["GresEclats0", "HerbesFolles", "HerbesLupin0", "GresEclats1"]
                    ),
                    g.sol(p.x, p.z, -0.021),
                    r.random() * tau,
                    r.uniform(0.431, 1.452),
                )


def _foins(g):
    r = Random(81576)
    o = g.lot("PatureSud_Foins", "Relais")
    for i, (x, z, e) in enumerate(
        [
            (77.0, 1913.0, 1.0),
            (80.0, 1910.0, 0.688),
            (80.56, 1915.91, 0.735),
            (-207.0, 1802.0, 0.761),
            (-202.0, 1804.0, 0.962),
            (520.0, 2327.0, 1.161),
            (527.0, 2328.0, 0.866),
            (1488.0, 2376.0, 1.004),
            (1494.0, 2370.0, 0.751),
        ]
    ):
        p = g.sol(x, z, -0.092)
        if g.carte.mesure(x, z, g.carte.v) < 5.4:
            continue
        for j, (bas, haut, r1, r2) in enumerate(
            [
                (-0.576, 0.462, 2.382, 2.102),
                (0.262, 1.521, 2.131, 1.927),
                (1.245, 2.073, 2.164, 1.672),
                (1.878, 3.761, 1.865, 0.371),
                (3.34, 3.882, 0.755, 0.119),
            ]
        ):
            o.fut(
                p + Y * bas * e,
                p + Y * haut * e,
                r1 * e,
                r2 * e,
                r.choice(["c0924f", "bf8c49", "dbaf5f"]),
                CHAUME,
                16,
            )
            for k in range(65):
                a = tau * k / 65
                u = X * cos(a) + Z * sin(a)
                t = X * sin(a) - Z * cos(a)
                h = p + Y * haut * e + u * r2 * e
                q = (
                    p
                    + Y * (bas - r.uniform(0.033, 0.239)) * e
                    + u * (r1 + r.uniform(0.062, 0.208)) * e
                )
                o.face(
                    [
                        q + t * e * 0.127,
                        h + u * 0.026,
                        h + u * 0.026 - t * e * 0.209,
                        q - t * e * r.uniform(0.029, 0.121),
                    ],
                    r.choice(["a7783b", "f2cd7a", "c59543", "ddaf59", "a57434"]),
                    CHAUME,
                )
        o.fut(p + Y * 3.661 * e, p + Y * 4.29 * e, 0.113, 0.087, "63402a", BOIS, 7)
        g.appuis.fut(
            p - Y * e * 0.52, p + Y * 1.729 * e, 2.279 * e, 2.06 * e, "ffffff", n=12
        )
        g.appuis.fut(
            p + Y * 1.725 * e, p + Y * 3.875 * e, 2.027 * e, 0.217 * e, "ffffff", n=12
        )
        for k in range(267):
            a = r.random() * tau
            q = p + (X * cos(a) + Z * sin(a)) * r.uniform(2.12, 6.87) * e
            if g.carte.mesure(q.x, q.z, g.carte.v) < 2.67:
                continue
            g.poser(
                r.choice(["Chaume0", "Chaume1", "HerbesFolles", "Herbes2", "Herbes3"]),
                g.sol(q.x, q.z, -0.022),
                r.uniform(0, tau),
                r.uniform(0.399, 1.184),
            )


def installer(g):
    _lit(g)
    _pierre(g)
    _tamaris(g)
    _saillies(g)
    _foins(g)
