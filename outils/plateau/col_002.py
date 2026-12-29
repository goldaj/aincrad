"""Les ocres et le col. Géométrie locale de sites.cjs, détails à hauteur d’œil."""

from math import cos, sin, pi, tau
from random import Random

import numpy as np


def chemins():
    from urbus_plan import lire, local

    t = lire("itineraires.json")["troncons"]

    def point(cle, i):
        _, u, v, h = t[cle]["points"][i]
        return [*local(u, v), h]

    return {
        "vasques": [
            point("ocre", 117),
            [-1324, 5454, 3.126],
            [-1336, 5460, 3.196],
            [-1350, 5467, 3.29],
            [-1362, 5470, 3.31],
            [-1368, 5473, 3.31],
        ],
        "clochettes": [
            point("balcon", -1),
            [-2125, 6944, 2.55],
            [-2130, 6948, 2.555],
            [-2136, 6949, 2.606],
            [-2137, 6954, 2.606],
            [-2134, 6956, 2.592],
        ],
    }


def relief(est, sud, h, d):
    for nom, x, z, alt in [
        ("vasques", -1375.0, 5474.0, 3.31),
        ("clochettes", -2136.0, 6949.0, 2.55),
    ]:
        k = (
            slice(*sud.searchsorted([z - 61, z + 61])),
            slice(*est.searchsorted([x - 70, x + 78])),
        )
        a, b = np.meshgrid(est[k[1]], sud[k[0]])

        def f(t):
            return np.clip(t, 0.0, 1.0) ** 2 * (3.0 - 2.0 * np.clip(t, 0.0, 1.0))

        t = chemins()[nom]
        if nom == "vasques":
            r = f((42.0 - np.hypot((a - x) * 1.32, b - z)) / 16.0)
            h[k] += (alt - h[k]) * r
        else:
            h[k] += (alt - h[k]) * f((29.0 - np.hypot(a - x, b - z)) / 10.0)
        dist = np.full_like(a, 1e6, dtype=float)
        cible = np.zeros_like(dist)
        for (u, v, y), (l, m, w) in zip(t, t[1:]):
            px, pz = l - u, m - v
            valeur = np.clip(
                ((a - u) * px + (b - v) * pz) / (px * px + pz * pz), 0.0, 1.0
            )
            delta = np.hypot(a - u - valeur * px, b - v - valeur * pz)
            ok = delta < dist
            dist[ok] = delta[ok]
            cible[ok] = y + valeur[ok] * (min(w, alt) - y)
        h[k] += (
            (np.minimum(cible, alt) - h[k])
            * f((12.0 - dist) / 6.0)
            * f((d[k] - 4.0) / 4.0)
        )
        d[k] = np.minimum(d[k], dist)


def _toit(g, o, p):
    from maillage import X, Y, Z, BOIS, LAITON, CUIVRE, FER, melange
    from clocher_falun import _cloche

    c = g.appuis

    def pan(a):
        u = X * cos(a) + Z * sin(a)
        v = Z * cos(a) - X * sin(a)

        def point(w, r):
            return p + u * w + v * r + Y * (7.641 - 0.797 * r + 0.038 * r * r)

        # Chaque rang repose sur un profil creux. Les joints se décalent au rang suivant.
        base = [point(-5.5, 5.5), point(5.5, 5.5), point(0.0, 0.0)]
        o.face([q - Y * 0.139 for q in reversed(base)], "865133", BOIS)
        for j in range(12):
            r = 5.5 * (1.0 - j / 12.0)
            s = r - 5.5 / 12.0
            a = point(-r, r)
            b = point(r, r)
            k = point(s, s)
            l = point(-s, s)
            face = [a, b, k, l] if j < 11 else [a, b, k]
            c.face(face)
            o.face(face, melange("357e86", 1.14 + 0.09 * cos(j * 2.15)), CUIVRE)
            o.face([a - Y * 0.073, b - Y * 0.073, b, a], "7bc8bd", CUIVRE)
            o.face(
                [a - Y * 0.073, b - Y * 0.073, k - Y * 0.073, l - Y * 0.073]
                if j < 11
                else [a - Y * 0.073, b - Y * 0.073, k - Y * 0.073],
                "68493a",
                BOIS,
            )
            for i in range(-j % 2 - 64, 65, 2):
                w = i * 0.271
                if abs(w) >= s - 0.098:
                    continue
                o.fut(
                    point(w, r) + Y * 0.002,
                    point(w, s) + Y * 0.001,
                    0.028,
                    0.026,
                    "85bfa6",
                    CUIVRE,
                    n=5,
                )
        for j in range(6):
            a = point(j * 5.5 / 6.0, j * 5.5 / 6.0)
            b = point((j + 1) * 5.5 / 6.0, (j + 1) * 5.5 / 6.0)
            o.fut(a, b, 0.096, 0.119, "b9a169", LAITON, n=8)
        m = point(0.0, 5.5)
        o.bloc(m - Y * 0.212, (11.05, 0.29, 0.187), "673a25", BOIS, axes=(u, Y, v))
        o.fut(
            m - u * 5.55 - Y * 0.114,
            m + u * 5.55 - Y * 0.114,
            0.049,
            0.049,
            "dcaf65",
            LAITON,
            n=7,
        )
        for j in range(-4, 5):
            q = m + u * (1.145 * j)
            o.fut(
                q - Y * 0.13,
                point(j * 0.053, 0.45) - Y * 0.14,
                0.087,
                0.089,
                "76452d",
                BOIS,
                n=6,
            )
        for j in (-1, 0, 1):
            q = m + u * (3.429 * j) - Y * 0.292
            t = q - Y * (0.231 + 0.169 * (j == 0))
            o.fut(q, t, 0.023, 0.023, "774224", FER, n=7)
            _cloche(o, c, t, 0.223 if j else 0.34)

    for i in range(4):
        pan(0.16 + i * pi * 0.5)
    o.fut(p + Y * 7.534, p + Y * 8.351, 0.253, 0.057, "bd9755", LAITON, n=12)
    o.boule(p + Y * 8.129, (0.158, 0.236, 0.158), "50a69a", CUIVRE, n=12, etages=5)


def _kiosque(g, o):
    from maillage import X, Y, Z, V, BOIS, GRÈS, CUIVRE, LAITON
    from clocher_falun import _profil

    c = g.appuis
    p = V((-2136.0, 2.606, 6949.0))
    u = X * cos(0.16) + Z * sin(0.16)
    v = Z * cos(0.16) - X * sin(0.16)
    axes = (u, Y, v)
    _profil(
        o,
        c,
        p,
        32,
        0.0,
        [
            (7.32, -0.33, None, None),
            (6.92, -0.041, "b89c6e", GRÈS),
            (6.77, -0.018, "d8b785", GRÈS),
            (6.06, -0.018, "e1bd81", GRÈS),
            (5.91, -0.007, "9c6245", GRÈS),
            (5.0, 0.0, "d9b677", GRÈS),
            (4.06, 0.0, "b98f54", GRÈS),
            (3.91, 0.0, "815b43", GRÈS),
            (2.21, 0.0, "d6b679", GRÈS),
            (2.12, 0.0, "af7846", LAITON),
            (1.86, 0.0, "438479", CUIVRE),
        ],
    )
    for i in range(32):
        a, b = i * tau / 32.0, (i + 1) * tau / 32.0
        t, m = (
            p + 1.86 * (X * cos(a) + Z * sin(a)),
            p + 1.86 * (X * cos(b) + Z * sin(b)),
        )
        o.face([p, m, t], "d8b683" if i % 2 else "edd8b3", GRÈS)
        c.face([p, m, t])
    for dx in (-1, 1):
        for dz in (-1, 1):
            q = p + u * (3.74 * dx) + v * (3.74 * dz)
            c.bloc(q + Y * 2.503, (0.636, 5.25, 0.636), "ffffff", axes=axes)
            for w, h, y, co, mat in [
                (0.79, 0.237, 0.105, "ba8f61", GRÈS),
                (0.644, 0.81, 0.618, "955d46", GRÈS),
                (0.703, 0.123, 1.04, "d4aa73", GRÈS),
                (0.495, 3.54, 2.822, "6e3626", BOIS),
                (0.56, 0.14, 1.29, "429287", CUIVRE),
                (0.574, 0.18, 4.112, "b89355", LAITON),
                (0.81, 0.256, 4.518, "77412a", BOIS),
            ]:
                o.bloc(q + Y * y, (w, h, w), co, mat, axes)
            for vec in (u * dx, v * dz):
                o.fut(
                    q + Y * 3.376,
                    q + Y * 4.656 - vec * 1.308,
                    0.143,
                    0.177,
                    "985733",
                    BOIS,
                    n=6,
                )
                o.fut(
                    q + Y * 1.66 + vec * 0.25,
                    q + Y * 3.72 + vec * 0.25,
                    0.026,
                    0.026,
                    "edb867",
                    LAITON,
                    n=5,
                )
        for w, t in ((u, v), (v, -u)):
            q = p + t * 3.74 * dx + Y * 4.717
            o.bloc(q, (9.036, 0.313, 0.353), "74422d", BOIS, (w, Y, t))
            o.fut(
                q - w * 4.514 + t * 0.184,
                q + w * 4.514 + t * 0.184,
                0.04,
                0.04,
                "dcb876",
                LAITON,
                n=6,
            )
    _toit(g, o, p)
    q = V((-2134.0, 2.565, 6958.0))
    c.bloc(q + Y * 0.164, (4.1, 0.64, 0.676), "ffffff")
    for j in (-1, 1):
        o.bloc(q + Y * 0.163 + X * (1.569 * j), (0.313, 0.501, 0.687), "ba905f", GRÈS)
        for k in (-1, 1):
            for i in range(4):
                z = 6943.0 + 3.0 * i + 1.06 * j
                x = -2136.0 + k * (9.911 + 0.23 * cos(i * 4.0))
                g.poser("Herbes6", g.sol(x, z, -0.038), i * 0.5, 1.31)
    for j in (-1, 0, 1):
        o.bloc(q + Y * 0.441 + Z * (j * 0.208), (4.0, 0.147, 0.189), "94633b", BOIS)


def _source(g, o):
    from maillage import X, Y, Z, V, LIMBE, ROC
    from craie_blender import _couronne

    r = Random(471222)
    eau = g.lot("EauOcres", "Terrasses")
    for j in range(3):
        x, z = -1381.0 + j * 6.0, 5462.0 + j * 12.0
        p = V((x, 3.713 - j * 0.083, z))
        u = X * cos(0.72) + Z * sin(0.72)
        v = Z * cos(0.72) - X * sin(0.72)
        vect = []
        for i in range(64):
            a = i * tau / 64
            vect.append(
                (u * ((6 + j) * cos(a)) + v * (4 * sin(a)))
                * (1.0 + 0.037 * cos(5 * a + j) + 0.024 * sin(7 * a + j))
            )
        base = [g.sol(q.x + x, q.z + z, -0.46) for q in vect]
        for m, h, teinte in [
            (1.26, -0.263, "944d27"),
            (1.11, -0.03, "a94923"),
            (1.072, 0.081, "eb7342"),
            (1.0, 0.112, "ef9f4b"),
            (0.939, 0.134, "f8c575"),
            (0.915, 0.093, "eee1a5"),
            (0.88, -0.083, "938c58"),
            (0.68, -0.316, "668570"),
        ]:
            haut = [
                p + q * m + Y * (h + 0.024 * sin(i * 0.671 + j) + 0.019 * cos(i * 0.75))
                for i, q in enumerate(vect)
            ]
            _couronne(g, o, base, haut, teinte)
            base = haut
        for i, q in enumerate(vect):
            sol = [base[i - 1], p - Y * 0.45, base[i]]
            o.face(sol, "416e6c", ROC)
            g.appuis.face(sol)
            eau.face(
                [p, p + q * 0.912, p + vect[i - 1] * 0.912],
                "7eddbb",
                LIMBE,
                uv=[(0.5, 0.5), (0.998, 0.99), (0.993, 0.984)],
            )
    for i in range(50):
        x, z = -1350 + r.uniform(-40, -20), 5455 + r.uniform(-11, 1)
        if z > 5451 and x < -1371:
            continue
        g.poser(
            "GresEclats1" if i % 2 else "GresEclats2",
            g.sol(x, z, -0.064),
            r.random() * tau,
            r.uniform(0.36, 1.31),
        )
    for j in range(106):
        x, z = r.uniform(-1396.0, -1386.0), r.uniform(5442.0, 5486.0)
        if x > -1391.0 and abs(z - 5462.0) < 9.0:
            continue
        g.poser(
            "HerbesFolles" if j % 4 else "HerbesLupin0",
            g.sol(x, z, -0.056),
            r.random() * tau,
            r.uniform(0.66, 1.41),
        )


def _replis(g, o):
    """Lèvres érodées, griffes de grès et îlots de joncs en retrait du chenal."""
    from gres_ouest import _lame, _touffe
    from maillage import LIMBE, Y, rotation, melange

    r = Random(254721)
    # Trois ressauts discontinus épousent le fond du cirque à l'ouest.
    for i in range(15):
        a = i * 0.193 - 1.32
        x, z = -1375.0 - 19.8 * cos(a), 5474.0 + 25.2 * sin(a)
        for k in range(3):
            _lame(
                g,
                o,
                x - k * 1.83 * cos(a),
                z + k * 2.53 * sin(a),
                r.uniform(2.94, 5.94),
                r.uniform(1.69, 3.06),
                (0.45 + k * 1.56) * r.uniform(0.58, 1.52),
                -1.57 + a + r.uniform(-0.35, 0.35),
                r,
            )
    for j in range(3):
        x, z = -1381.0 + 6.0 * j, 5462.0 + 12.0 * j
        for i in range(42):
            a = (i + r.random()) * tau / 42
            if cos(3 * a + j) + r.random() < 0.47:
                continue
            u, v = (6 + j) * cos(a), 4.0 * sin(a)
            for k in range(r.randrange(4, 13)):
                f = r.uniform(1.16, 1.47) if k else r.uniform(1.10, 1.27)
                s = x + f * (u * cos(0.72) - v * sin(0.72)) + r.uniform(-0.38, 0.38)
                t = z + f * (v * cos(0.72) + u * sin(0.72)) + r.uniform(-0.38, 0.38)
                if (s > -1370.0 and 5466.0 < t < 5476.0) or g.carte.mesure(
                    s, t, g.carte.v
                ) < 1.86:
                    continue
                p = g.sol(s, t, -0.049)
                if k == 0:
                    _lame(g, o, s, t, 0.76, 0.53, r.uniform(0.36, 0.65), a, r)
                elif k % 4 == 0:
                    g.poser("GresEclats2", p, r.random() * tau, r.uniform(0.35, 0.91))
                else:
                    # Fins roseaux bicolores. Pied dans les dépôts, haut incliné.
                    face, _, vent = rotation(a + r.random() * 4.0)
                    h = r.uniform(0.31, 1.06)
                    for n in range(11):
                        pied = (
                            p
                            + face * r.uniform(-0.21, 0.21)
                            + vent * r.uniform(-0.17, 0.17)
                        )
                        sommet = (
                            pied
                            + vent * r.uniform(-0.18, 0.39)
                            + Y * (h * r.uniform(0.65, 1.18))
                        )
                        coude = pied.lerp(sommet, 0.57) + Y * 0.094
                        coeur = r.choice(
                            ("728636", "99a135", "7b9831", "bfaa42", "57804a")
                        )
                        o.face(
                            [pied, coude - face * 0.029, sommet, coude], coeur, LIMBE
                        )
                        o.face(
                            [pied, coude, sommet, coude + face * 0.029],
                            melange(coeur, 1.29),
                            LIMBE,
                        )
                        if n == 0:
                            o.fut(
                                sommet - Y * 0.152,
                                sommet + Y * 0.031,
                                0.022,
                                0.011,
                                "964d27",
                                LIMBE,
                                n=5,
                            )
    # Les touffes suivent la cassure, sans rideau uniforme autour de la source.
    for i in range(81):
        x, z = -1370.0 + r.uniform(-18.0, 21.0), 5476.0 + r.uniform(-21.0, 21.0)
        if g.carte.mesure(x, z, g.carte.v) < 2.06 or x < -1361 and abs(z - 5474) < 17.0:
            continue
        _touffe(o, g.sol(x, z), r)
        for j in range(r.randrange(3, 10)):
            g.poser(
                "HerbesFolles" if j % 3 else "HerbesLupin0",
                g.sol(x + r.uniform(-1.4, 1.4), z + r.uniform(-1.0, 1.0), -0.04),
                r.random() * tau,
                r.uniform(0.41, 1.33),
            )


def installer(g):
    _replis(g, g.lot("CirqueFerrugineux", "Terrasses"))
    _kiosque(g, g.lot("Clochettes", "Terrasses"))
    _source(g, g.lot("TroisOcres", "Terrasses"))
