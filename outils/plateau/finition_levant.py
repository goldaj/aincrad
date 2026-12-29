"""Dépôts des sources, lisières et culture fruitière. Détails de l’atelier."""

from math import cos, sin, tau, hypot
from random import Random


def travertin(g, o, jet, d, j):
    """Nervures de roche et petits bourrelets en éventail sous les écoulements."""
    from maillage import ROC, LIMBE, Y, V, melange

    r = Random(299431 + j)
    x, z = d["centre"]
    p = V((x, d["eau"], z))
    contour = [V((a - x, 0.0, b - z)) for a, b in d["bord"]]
    for i, a in enumerate(contour):
        # Drusen de taille décroissante. Ménager des nappes de pierre nue.
        u = a.normalized()
        v = Y.cross(u)
        bruit = 0.5 + 0.24 * sin(i * 0.344 + j) + 0.21 * cos(i * 0.187 - 0.6 * j)
        if 8 <= i <= 21:
            bruit *= 0.27
        if bruit < 0.28:
            continue
        for k in range(1 + int(bruit * 5)):
            b = a.lerp(contour[i - 1], r.random())
            t = r.uniform(-0.041, 0.051)
            q = p + b * (0.986 + t) + Y * (0.096 - abs(t) * 2.22 - max(0.0, t) * 1.99)
            e = (0.13 + bruit * 0.49) * r.uniform(0.31, 1.0)
            o.boule(
                q,
                (e, 0.023 + 0.162 * e, e * 0.86),
                melange("f9e8c8", r.uniform(0.84, 1.08)),
                ROC,
                6,
                3,
            )
            if k == 1 and bruit > 0.55:
                # Calcite en feuillets débordant sur la face aval.
                for m in range(3):
                    a0 = (
                        p
                        + b * 1.019
                        + u * (0.29 * m + 0.123)
                        + Y * (-0.049 * m - 0.042)
                    )
                    o.boule(
                        a0,
                        (0.39 + 0.083 * m, 0.112, 0.51 + 0.163 * m),
                        "dec597" if m == 1 else "f4e3ba",
                        ROC,
                        8,
                        3,
                    )
        if bruit > 0.67:
            for k in range(6):
                q = (
                    p
                    + a * 0.969
                    + v * r.uniform(-0.54, 0.48)
                    + u * r.uniform(-0.36, 0.71)
                )
                q.y += 0.072
                o.boule(
                    q,
                    (0.113, 0.073, 0.146),
                    r.choice(("f0dbac", "bca573", "ecd7ad")),
                    ROC,
                    5,
                    3,
                )

    # La chute se résorbe sur des festons de calcite au pied des vasques.
    for i in range(8, 22):
        a = contour[i]
        u = a.normalized()
        v = Y.cross(u)
        pied = g.sol(x + 1.052 * a.x, z + 1.052 * a.z, 0.036)
        for k in range(3):
            q = pied + v * r.uniform(-0.68, 0.74) + u * r.uniform(-0.22, 0.71)
            q.y = max(q.y, 2.053)
            e = r.uniform(0.387, 0.84)
            o.boule(q, (e, 0.107, 0.82 * e), "e7d6b7", ROC, 9, 3)
            jet.boule(
                q + Y * 0.099, (0.85 * e, 0.036, 0.627 * e), "e4fafa", LIMBE, 9, 3
            )
    # Petits massifs de rive, irréguliers même quand le bord est rond.
    for i, a in enumerate(contour):
        if 7 <= i <= 22 or r.random() < 0.54:
            continue
        u = a.normalized()
        v = Y.cross(u)
        for k in range(r.randrange(4, 11)):
            b = a * 1.044 + u * r.uniform(0.8, 5.6) + v * r.uniform(-1.9, 1.9)
            q = g.sol(x + b.x, z + b.z, -0.042)
            if (
                g.carte.mesure(q.x, q.z, g.carte.v) < 3.55
                or hypot(q.x - 4600, q.z - 4118) < 2.33
            ):
                continue
            nom = r.choice(
                (
                    "HerbesRive0",
                    "HerbesRive1",
                    "HerbesFolles",
                    "GresEclats0",
                    "HerbesLupin1",
                    "HerbesFougeres",
                )
            )
            g.poser(nom, q, r.random() * tau, r.uniform(0.36, 1.03))


def recolte(g, hangar, pressoir):
    from maillage import Y, BOIS, FER, FRUIT, LIMBE
    from verger_002 import _fruit, fruitiers

    r = Random(12294)
    # Clayettes. Les dernières tranches ont déjà pris une couleur de miel.
    a = hangar
    for s in (-1, 1):
        for k in range(4):
            h = 0.147 + k * 0.489
            for j in range(6):
                if (s == 1 and j > 3 and k == 3) or r.random() < 0.13:
                    continue
                z = -1.173 + j * 0.495
                x = s * 2.916
                a.bloc(x, h + 0.102, z, (0.745, 0.048, 0.41), "c88943", BOIS)
                for m in (-1, 1):
                    a.bloc(
                        x + m * 0.355,
                        h + 0.162,
                        z,
                        (0.052, 0.101, 0.43),
                        "9e5e2e",
                        BOIS,
                    )
                for m in range(3):
                    for n in range(2):
                        q = a.p(
                            x + (m - 1) * 0.201 + r.uniform(-0.018, 0.018),
                            h + 0.135,
                            z + (n - 0.5) * 0.198,
                        )
                        if k > 1:
                            _fruit(a.o, q + Y * 0.057, 0.091, r)
                        else:
                            a.o.fut(
                                q,
                                q + Y * 0.033,
                                0.087,
                                0.081,
                                "e4a247" if k else "f3c771",
                                FRUIT,
                                n=8,
                            )
                            a.o.fut(
                                q + Y * 0.033,
                                q + Y * 0.036,
                                0.055,
                                0.054,
                                "f4dba4",
                                FRUIT,
                                n=7,
                            )
    for t in range(11):
        # Poires nouées en chapelet aux poutres du séchoir.
        x = -2.18 + t * 0.427
        f = 2.26 + 0.171 * cos(t * 1.94)
        a.lien((x, 2.937, 2.319), (x, f, 2.319), 0.017, "bb974c", BOIS)
        for k in range(5):
            q = a.p(
                x + 0.035 * sin(2.4 * k), f + 0.088 * k, 2.319 + 0.037 * cos(k * 2.4)
            )
            _fruit(a.o, q, 0.07, r)

    # Enseigne double face, fer noir, douelles et fruit de cuivre repoussé.
    a = pressoir
    x = -a.largeur * 0.5 + 0.79
    z = a.profondeur * 0.5 - 0.79
    a.bloc(x - 0.84, 3.376, z, (1.89, 0.1, 0.104), "54342b", BOIS)
    a.lien((x, 2.617, z), (x - 0.74, 3.37, z), 0.075, "603726", BOIS)
    for d in (-1, 1):
        a.lien(
            (x - 1.11 + 0.375 * d, 3.37, z),
            (x - 1.11 + 0.375 * d, 2.966, z),
            0.034,
            "43363b",
            FER,
        )
    p = a.p(x - 1.11, 2.46, z)
    a.o.fut(p - a.w * 0.096, p + a.w * 0.096, 0.66, 0.66, "623924", BOIS, n=20)
    for s in (-1, 1):
        q = p + a.w * 0.099 * s
        a.o.fut(q, q + a.w * 0.021 * s, 0.588, 0.588, "c68a3a", FER, n=20)
        a.o.fut(
            q + a.w * 0.022 * s, q + a.w * 0.043 * s, 0.541, 0.541, "274748", BOIS, n=20
        )
        for m in (-1, 1):
            t = q + a.u * (0.094 * m) - Y * 0.036 + a.w * 0.056 * s
            a.o.fut(t, t + a.w * 0.034 * s, 0.221, 0.219, "efa32c", FRUIT, n=12)
        a.o.poutre(
            q + Y * 0.114 + a.w * 0.059 * s,
            q + Y * 0.351 + a.w * 0.059 * s,
            0.038,
            "955025",
            BOIS,
        )
        a.o.boule(
            q + a.u * 0.119 + Y * 0.286 + a.w * 0.065 * s,
            (0.136, 0.069, 0.056),
            "9bb852",
            LIMBE,
            7,
            3,
        )
    for x, z, _ in fruitiers():
        for j in range(17):
            t = r.random() * tau
            d = r.uniform(0.44, 2.31)
            q = g.sol(x + d * cos(t), z + d * sin(t), -0.04)
            g.poser(
                r.choice(("Herbes3", "Herbes0", "HerbesFolles", "HerbesLupin0")),
                q,
                r.random() * tau,
                r.uniform(0.42, 0.916),
            )
        for j in range(3):
            t = r.random() * tau
            q = g.sol(x + cos(t) * 1.07, z + sin(t) * 1.07, 0.04)
            _fruit(pressoir.o, q, r.uniform(0.066, 0.099), r)


def lisieres(g):
    r = Random(16671131)
    for x, z, rx, rz in (
        (4540, 4063, 104, 75),
        (4380, 1960, 95, 84),
        (4900, 2790, 73, 71),
        (5550, 3850, 79, 73),
    ):
        for i in range(235):
            a = r.random() * tau
            t = r.uniform(0.191, 1.23)
            u = x + rx * cos(a) * t
            v = z + rz * sin(a) * t
            if x == 4540 and t < 0.821:
                continue
            if x == 4380 and (
                hypot(u - 4393, v - 1954) < 11 or hypot(u - 4368, v - 1974) < 7
            ):
                continue
            for j in range(r.randrange(6, 19)):
                b, c = u + r.gauss(0.0, 2.83), v + r.gauss(0.0, 1.64)
                if g.carte.mesure(b, c, g.carte.v) < 3.32:
                    continue
                if x == 4380 and (
                    abs(b - 4393) < 9.2
                    and abs(c - 1954) < 6.8
                    or abs(b - 4368) < 5.4
                    and abs(c - 1974) < 4.2
                ):
                    continue
                p = g.sol(b, c, -0.044)
                if j == 0 and x != 4380:
                    g.poser(
                        "GresEclats" + str(i % 3),
                        p,
                        r.random() * tau,
                        r.uniform(0.39, 1.08),
                    )
                else:
                    g.poser(
                        (
                            "HerbesLupin1",
                            "HerbesRonces",
                            "HerbesFolles",
                            "Herbes0",
                            "Herbes4",
                            "Herbes5",
                        )[j % 6],
                        p,
                        r.random() * tau,
                        r.uniform(0.41, 1.096),
                    )


def degager(plan):
    """Retirer des semis de plein champ qui pousseraient dans les vasques."""

    def dans(x, z):
        for d in plan["sources"]["eaux"]:
            a, b = d["centre"]
            if abs(x - a) > 46.0 or abs(z - b) > 34.0:
                continue
            # Recul de 8 % pour laisser les affleurements de calcite à nu.
            q = d["bord"]
            u, v = a + (x - a) / 1.08, b + (z - b) / 1.08
            if (
                sum(
                    1
                    for (x1, h), (x2, k) in zip(q, q[1:] + q[:1])
                    if (h <= v < k or k <= v < h)
                    and u < x1 + (x2 - x1) * (v - h) / (k - h)
                )
                % 2
            ):
                return True
        return False

    for nom, lot in plan["motifs"].items():
        if not nom.startswith(("Herbes", "GresEclats")):
            continue
        i = plan["avant_terrasses"].get(nom, 0)
        lot[i:] = [t for t in lot[i:] if not dans(t[0], t[2])]
