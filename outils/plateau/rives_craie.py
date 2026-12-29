"""Débris de craie, berges fleuries et petits bouquets des roches du levant."""

from math import cos, sin, tau, hypot
from random import Random

from maillage import X, Y, Z, LIMBE, PETALE, MOUSSE, ROC, TRONC, melange
from urbus_flore import couronne, feuille


def _touffe(o, p, h, ton, r, floraison=False):
    a0 = r.random() * tau
    for i in range(7):
        a = a0 + 2.39 * i
        u = X * cos(a) + Z * sin(a)
        q = p + (u * r.uniform(0.12, 0.7) + Y * r.uniform(0.49, 1.08)) * h
        feuille(o, p, q, Y.cross(u) * (0.119 * h), melange(ton, r.uniform(0.79, 1.13)))
    if not floraison:
        return
    q = p + Y * h * 1.07
    o.fut(p, q, 0.009, 0.006, ton, LIMBE, n=3)
    col = r.choice(("f0b547", "fee187", "f1d9d4", "fff2c9", "fdb968"))
    for j in range(5):
        a = a0 + tau * j / 5.0
        u = X * cos(a) + Z * sin(a)
        o.face(
            [
                q,
                q + u * 0.046 + Y.cross(u) * 0.039,
                q + u * 0.087 + Y * 0.037,
                q + u * 0.044 - Y.cross(u) * 0.039,
            ],
            col,
            PETALE,
        )
    o.boule(q + Y * 0.021, (0.034, 0.029, 0.035), "d77922", PETALE, 5, 3)


def _aulne(g, o, p, h, i, r, sec):
    # Des ramures inclinées vers les éclats de lumière au-dessus de l'eau.
    a = 2.39 * i
    u = X * cos(a) + Z * sin(a)
    pied = p - Y * 0.23
    coude = p + (u * 0.07 + Y * 0.29) * h
    tige = p + (Y * 0.73 - u * 0.024) * h
    o.fut(pied, coude, 0.052 * h, 0.031 * h, "514438", TRONC, n=8)
    o.fut(coude, tige, 0.032 * h, 0.017 * h, "695643", TRONC, n=7)
    g.appuis.fut(pied, coude, 0.049 * h, 0.032 * h, "ffffff", n=7)
    g.appuis.fut(coude, tige, 0.032 * h, 0.016 * h, "ffffff", n=6)
    for j in range(8):
        u = X * cos(a + j * 2.39) + Z * sin(a + j * 2.39)
        q = coude.lerp(tige, j * 0.134)
        b = q + (u * r.uniform(0.175, 0.371) + Y * r.uniform(0.202, 0.32)) * h
        o.fut(q, b, 0.023 * h, 0.006 * h, "68523b", TRONC, n=5)
        ton = r.choice(
            ("bc7f38", "d9a64a", "c7a845")
            if sec
            else ("5a812e", "62963f", "a4b344", "719934")
        )
        couronne(o, b, a, (0.246 * h, 0.189 * h, 0.217 * h), ton, j, True)
        for k in range(4):
            t = a + k * 2.39
            v = X * cos(t) + Z * sin(t)
            c = b + (v * 0.184 + Y * r.uniform(-0.082, 0.041)) * h
            couronne(
                o,
                c,
                t,
                (0.116 * h, 0.098 * h, 0.119 * h),
                melange(ton, 1.0 + 0.041 * k),
                k * 0.54,
                False,
            )
            if sec or k > 1:
                continue
            for l in range(5):
                d = c + Y.cross(v) * r.uniform(-0.085, 0.085) * h
                q = d - Y * r.uniform(0.113, 0.262) * h + v * 0.028 * h
                feuille(o, d, q, Y.cross(v) * 0.033 * h, melange(ton, 0.73 + 0.083 * l))


def _rochers(g, o, p, taille, r, sec):
    # Les éclats suivent trois familles de taille au pied des grands bancs.
    ton = r.choice(
        ("b6744a", "925d38", "c48b57")
        if sec
        else ("ac946b", "dac9a2", "cabc92", "a39c79")
    )
    for j in range(6):
        a = tau * r.random()
        s = taille * (1.0 if j == 0 else r.uniform(0.123, 0.531))
        q = (
            p
            if j == 0
            else g.sol(p.x + cos(a) * taille * 1.23, p.z + sin(a) * taille * 1.07)
        )
        h = s * r.uniform(0.34, 0.79)
        o.boule(q, (s, h, s * 0.789), melange(ton, r.uniform(0.76, 1.17)), ROC, 8, 4)
        if h > 0.26:
            g.appuis.fut(q - Y * 0.27, q + Y * h, 0.836 * s, 0.371 * s, "ffffff", n=7)
        if j == 0 and not sec:
            o.boule(
                q + Y * h * 0.68,
                (s * 0.746, h * 0.404, s * 0.557),
                "758338",
                MOUSSE,
                9,
                4,
            )


def _banquette(g, o, d, r):
    x, z = d["centre"]
    for i, (u, v) in enumerate(d["bord"]):
        h = d["eau"]
        if g.carte.mesure(u, v, g.carte.v) < 3.42:
            continue
        p = g.sol(u, v)
        p.y = h - 0.018
        s = r.uniform(0.087, 0.404)
        if i % 3 == 0:
            o.boule(
                p,
                (s, 0.119, s * 0.74),
                r.choice(("e7d4a9", "d5cba7", "aa9865")),
                ROC,
                7,
                3,
            )
        if i % 5 == 1:
            _touffe(o, p, r.uniform(0.179, 0.397), "88a24c", r, True)
        a = 0.33 + r.random() * 0.54
        d0 = max(0.1, hypot(u - x, v - z))
        p = g.sol(u + a * (u - x) / d0, v + a * (v - z) / d0, -0.039)
        _touffe(
            o,
            p,
            r.uniform(0.14, 0.68),
            r.choice(("8f9e3b", "55883e", "a1b453")),
            r,
            i % 4 == 1,
        )


def installer(g):
    r = Random(620102)
    # Trois milieux. Les arbres fixes suivent la brèche et le vent du site.
    for i, (x, z, sec) in enumerate(
        ((3886.0, 6095.0, False), (4081.0, 5508.0, False), (4450.0, 5090.0, True))
    ):
        o = g.lot("SousRive" + str(i), "Terrasses")
        if i == 0:
            _banquette(g, o, g.plan["craie"][-1], r)
        if i == 1:
            for d in g.plan["craie"][:7]:
                _banquette(g, o, d, r)
        for j in range(36):
            a = 2.39 * j + r.uniform(-0.14, 0.14)
            t = r.uniform(22.0, 59.0) if i != 2 else r.uniform(28.0, 53.0)
            u, v = x + cos(a) * t, z + sin(a) * t
            if g.carte.mesure(u, v, g.carte.v) < 7.1:
                continue
            if i == 0 and abs(u - x) < 12.0 and abs(v - z) < 33.0:
                continue
            if i == 1 and abs(u - x - 0.51 * (v - z)) < 8.0 and abs(v - z) < 25.0:
                continue
            p = g.sol(u, v)
            if j % 3 or (sec and j % 2):
                _rochers(g, o, p, r.uniform(0.56, 2.4), r, sec)
            else:
                _aulne(
                    g,
                    o,
                    p,
                    r.uniform(3.21, 6.21) if sec else r.uniform(5.43, 10.01),
                    j,
                    r,
                    sec,
                )
        for j in range(158):
            a = r.random() * tau
            t = r.uniform(6.0, 47.0)
            u, v = x + t * cos(a), z + t * sin(a)
            if i == 0 and abs(u - x) < 8.0 and abs(v - z) < 25.0:
                continue
            if i == 1 and abs(u - x - 0.51 * (v - z)) < 6.9 and abs(v - z) < 24.0:
                continue
            if g.carte.mesure(u, v, g.carte.v) < 3.69:
                continue
            for k in range(4):
                p = g.sol(
                    u + r.uniform(-1.27, 1.27), v + r.uniform(-1.26, 1.26), -0.062
                )
                _touffe(
                    o,
                    p,
                    r.uniform(0.178, 0.74),
                    r.choice(
                        ("b69c45", "929043", "a7ab48")
                        if sec
                        else ("567e3b", "678737", "99aa4c")
                    ),
                    r,
                    k == 0,
                )


def corniche(g, centre, sommets):
    # Les plantes prennent racine sur la vraie ligne de rupture du banc.
    o = g.lot("SousRive0", "Terrasses")
    r = Random(int(centre.x * 413 + centre.z * 913))
    for j, b in enumerate(sommets):
        a = sommets[j - 1]
        if abs(b.x - 3886.0) < 3.41 or g.carte.mesure(b.x, b.z, g.carte.v) < 3.0:
            continue
        for i in range(3):
            p = a.lerp(b, (i + 0.43) / 3.0) - Y * 0.074
            _touffe(o, p, r.uniform(0.314, 0.811), "7c9f39", r, i == 0)
        if j % 2:
            continue
        sens = (b - centre).normalized()
        q = b
        for i in range(9):
            t = (
                q
                - Y * 0.175
                + sens * (0.183 if i < 3 else 0.028)
                + X * (0.037 * sin(i))
            )
            o.fut(q, t, 0.023, 0.021, "475d2e", LIMBE, n=3)
            feuille(
                o,
                t,
                t + X * 0.152 * (-1 if i % 2 else 1) - Y * 0.271 + Z * 0.137,
                Z * 0.102,
                "608737",
            )
            q = t
