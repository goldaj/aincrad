"""Trois vasques en gradins, matériaux et végétation des sources du levant.

Le dessin du plateau indique les emprises et le semis. Les veinures, les
dénivelés et le lit du déversoir sont des choix de la promenade.
"""

from math import cos, sin, tau
from random import Random


def vasques():
    nappes = []
    for j in range(3):
        x, z = 4487.0 + 50 * j, 4037.0 + 32 * j
        u, v = 38.0 - 4 * j, 22.0 - 2 * j
        bord = []
        for i in range(144):
            t = tau * i / 144
            # Les rebords de dépôt ont de larges lobes séparés par des morsures.
            k = (
                1.0
                + 0.034 * sin(t * 5.0 + j)
                + 0.025 * cos(t * 7.0 + 0.44 * j)
                + 0.019 * sin(t * 11.0)
            )
            a = u * k * cos(t)
            b = v * k * sin(t)
            bord.append(
                [
                    round(x + a * cos(0.22) + b * sin(0.22), 4),
                    round(z + b * cos(0.22) - a * sin(0.22), 4),
                ]
            )
        nappes.append(dict(centre=[x, z], eau=3.12 - 0.357 * j, bord=bord))
    return nappes


def modeles(g):
    from maillage import V, X, Y, Z, TRONC, LIMBE, melange
    from urbus_flore import couronne, feuille

    for i, teinte in enumerate(("e9ae43", "edc648", "e09937")):
        pres = g.modele("BosquetAmbre" + str(i))
        loin = g.modele("CimeAmbre" + str(i))
        r = Random(311014 + i)
        # Chaque espèce garde un tronc fourchu et la découpe des masses
        # dans ses deux portées. Le diamètre de base vaut cinq mètres.
        origine = V((0.0, -0.23, 0.0))
        coude = V((0.15, 1.67, 0.04))
        cime = V((-0.21, 3.54, 0.18))
        for o in (pres, loin):
            o.fut(origine, coude, 0.278, 0.183, "675038", TRONC, n=7)
            o.fut(coude, cime, 0.19, 0.087, "755538", TRONC, n=6)
        for j in range(9):
            a = 2.39 * j + i * 0.906
            u = X * cos(a) + Z * sin(a)
            v = Y.cross(u)
            base = coude.lerp(cime, j / 10.0)
            p = (
                base
                + u * r.uniform(1.0, 1.58) * (1.0 - 0.006 * j * j)
                + Y * r.uniform(1.09, 1.76)
            )
            ton = melange(teinte, 0.75 + 0.043 * j)
            for o in (pres, loin):
                o.fut(base, p, 0.098, 0.033, "715236", TRONC, n=5)
                couronne(o, p, a, (1.18, 0.81, 1.07), ton, j * 0.62, o is pres)
            for m in range(4):
                t = a + m * 2.39
                centre = (
                    p + (X * cos(t) + Z * sin(t)) * 0.93 + Y * r.uniform(-0.24, 0.15)
                )
                couronne(
                    pres,
                    centre,
                    t,
                    (0.531, 0.394, 0.493),
                    melange(ton, 1.09),
                    0.87 * j,
                    False,
                )
            for m in range(18):
                pied = (
                    p
                    + u * r.uniform(0.65, 1.12)
                    + v * r.uniform(-0.57, 0.57)
                    + Y * r.uniform(-0.39, 0.53)
                )
                feuille(
                    pres,
                    pied,
                    pied + u * 0.30 + Y * r.uniform(-0.2, 0.12),
                    v * 0.131,
                    melange(ton, r.uniform(0.81, 1.19)),
                    LIMBE,
                )


def _rivage(g, roche, eau, d, r):
    from maillage import Y, V, ROC, LIMBE, melange

    x, z = d["centre"]
    p = V((x, d["eau"], z))
    anneau = [V((a - x, 0.0, b - z)) for a, b in d["bord"]]
    precedent = [g.sol(x + a.x * 1.042, z + a.z * 1.042, -0.55) for a in anneau]
    for j, (k, h, ton) in enumerate(
        (
            (1.04, -0.315, "a48c60"),
            (1.027, -0.224, "c3a576"),
            (1.031, -0.171, "e1d3a6"),
            (1.012, -0.056, "baa278"),
            (0.999, 0.055, "e8d4a0"),
            (0.982, 0.099, "f6ebc5"),
            (0.94, 0.071, "ede4c2"),
            (0.93, -0.052, "a8cab3"),
            (0.90, -0.27, "7aa495"),
        )
    ):
        suite = [
            p
            + a * k
            + Y * (h + 0.021 * sin(0.54 * i + 0.3 * j) + r.uniform(-0.012, 0.012))
            for i, a in enumerate(anneau)
        ]
        for i, b in enumerate(suite):
            points = [precedent[i - 1], suite[i - 1], b, precedent[i]]
            roche.face(points, melange(ton, 0.96 + 0.055 * sin(i * 0.27)), ROC)
            g.appuis.face(points)
        precedent = suite
    # Les triangles du fond restent courts pour les secteurs de collision.
    for j in range(1, 5):
        suite = [p - Y * 0.275 + a * (0.9 - 0.18 * j) for a in anneau]
        for i, b in enumerate(suite):
            points = [precedent[i - 1], suite[i - 1], b, precedent[i]]
            roche.face(points, "6ca59e", ROC)
            g.appuis.face(points)
        precedent = suite
    for i, a in enumerate(anneau):
        t = [p - Y * 0.275, precedent[i], precedent[i - 1]]
        roche.face(t, "558f8c", ROC)
        g.appuis.face(t)
        eau.face(
            [p, p + a * 0.936, p + anneau[i - 1] * 0.936],
            "85dcd3",
            LIMBE,
            uv=[(0.5, 0.5), (0.99, 0.99), (0.983, 0.99)],
        )


def _deversoir(g, pierre, jet, d, j, r):
    from maillage import Y, V, LIMBE, ROC

    x, z = d["centre"]
    p = V((x, d["eau"], z))
    # Les 27 traits du dessin se regroupent sur le rebord sud-est.
    debut = 8
    for i in range(27):
        t = debut + i * 0.492 + .155 * sin(1.69*i + j)
        k = int(t)
        u = V((d["bord"][k][0] - x, 0.0, d["bord"][k][1] - z))
        v = V((d["bord"][k + 1][0] - x, 0.0, d["bord"][k + 1][1] - z))
        a = u.lerp(v, t - k)
        n = a.normalized()
        b = Y.cross(n) * r.uniform(0.081, 0.409)
        avant = None
        for m, (q, h) in enumerate(
            (
                (0.92, 0.013),
                (0.955, 0.123),
                (0.984, 0.153),
                (1.016, 0.093),
                (1.037, -0.104),
                (1.051, 2.025 - p.y),
            )
        ):
            bord = p + q * a + h * Y
            if m:
                jet.face(
                    [avant - b, avant + b, bord + b, bord - b],
                    "9ce8de",
                    LIMBE,
                    uv=[
                        (0.0, 0.113 * (m - 1)),
                        (1.0, 0.113 * (m - 1)),
                        (1.0, 0.113 * m),
                        (0.0, 0.113 * m),
                    ],
                )
            avant = bord
        if not i % 2:
            pierre.boule(avant - Y * 0.061, (0.31, 0.119, 0.23), "d4ceb0", ROC, 7, 3)


def installer(g):
    from maillage import Y
    import sente_sources
    from craie_blender import _rocher

    r = Random(450180)
    pierre = g.lot("Travertin", "Sources")
    eau = g.lot("EauTravertin", "Sources")
    jet = g.lot("FilsTravertin", "Sources")
    import finition_levant
    for j, d in enumerate(g.plan["sources"]["eaux"]):
        _rivage(g, pierre, eau, d, r)
        _deversoir(g, pierre, jet, d, j, r)
        finition_levant.travertin(g, pierre, jet, d, j)
    for i, (x, z, diametre) in enumerate(sente_sources.arbres()):
        e = diametre * 0.2
        p = g.sol(x, z, -0.11)
        g.poser(
            "BosquetAmbre" + str(i % 3),
            p,
            i * 2.39,
            (e, e * (1.07 + 0.097 * sin(0.32 * i)), e),
        )
        g.appuis.fut(p - Y * 0.3, p + Y * 2.38 * e, 0.265 * e, 0.168 * e, "ffffff", n=7)
    # Les affleurements commandent les petits blocs de leur pied, en
    # préservant une ouverture sur le dernier virage de la sente.
    for i in range(25):
        a = 0.891 + i * 0.206
        u, v = cos(a), sin(a)
        x, z = 4540.0 + 134.0 * u, 4063.0 + 108.0 * v
        p = g.sol(x, z, -2.61)
        k = 4.2 + 5.88 * (0.5 + 0.5 * cos(a * 3.1)) + 0.91 * sin(i * 1.16)
        _rocher(g, pierre, p, 7.88, 3.36 + k, 6.661, a, r)
        for t in range(4):
            q = g.sol(
                x - u * r.uniform(6.0, 12.0) + v * r.uniform(-4.0, 4.0),
                z - v * r.uniform(6.0, 12.0) + u * r.uniform(-4.0, 4.0),
                -0.86,
            )
            _rocher(
                g,
                pierre,
                q,
                r.uniform(1.31, 3.1),
                r.uniform(1.7, 3.14),
                r.uniform(1.54, 3.8),
                a + 0.374 * t,
                r,
            )
