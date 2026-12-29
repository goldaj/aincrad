"""Des gours à la cascade. Les centres, les 7 cuvettes et les 20 filets
suivent la carte V1. La craie et ses assises sont un dessin de l'atelier.
"""

from math import cos, sin, tau
from random import Random

from maillage import X, Y, Z, V, ROC, MOUSSE, LIMBE, PETALE, melange
from urbus_flore import feuille
import spire_002

CHAUX = "f3eedb"
GRIS = "baa995"
SEL = "d6dfd0"


def _couronne(g, o, anneau, autre, ton, mat=ROC, appui=True):
    for i, b in enumerate(anneau):
        a = anneau[i - 1]
        points = [a, autre[i - 1], autre[i], b]
        o.face(points, melange(ton, 0.955 + 0.054 * sin(i * 0.398)), mat)
        if appui:
            g.appuis.face(points)


def _gours(g, r):
    o = g.lot("GoursCraie", "Terrasses")
    eau = g.lot("GoursEau", "Terrasses")
    fleurs = g.lot("GoursFleurs", "Terrasses")
    for j, d in enumerate(g.plan["craie"]):
        y = d["eau"]
        x, z = d["centre"]
        centre = V((x, y, z))
        guide = [V((u, y, v)) - centre for u, v in d["bord"]]
        base = [g.sol(a, b, -0.53) for a, b in d["bord"]]
        for k, (rayon, h, ton) in enumerate(
            [
                (1.0, -0.099, GRIS),
                (0.99, 0.026, SEL),
                (0.967, 0.067, CHAUX),
                (0.899, 0.091, "e2dfb6"),
                (0.858, 0.038, CHAUX),
                (0.844, -0.074, "9cbb9c"),
                (0.76, -0.267, "639493"),
            ]
        ):
            suivant = [
                centre
                + v * rayon
                + Y * (h + 0.021 * sin(i * 0.65 + j) + 0.024 * cos(i * 0.46 + j))
                for i, v in enumerate(guide)
            ]
            _couronne(g, o, base, suivant, ton)
            base = suivant
        for i, v in enumerate(guide):
            sol = [base[i - 1], centre - Y * 0.291, base[i]]
            o.face(sol, "84bcba", ROC)
            g.appuis.face(sol)
            # Une même surface porte la couleur de fond et les rides, puis
            # s'enfonce de quelques millimètres dans le rebord irrégulier.
            eau.face(
                [centre, centre + v * 0.891, centre + guide[i - 1] * 0.891],
                "69e2d3",
                LIMBE,
                uv=[(0.5, 0.5), (0.99, 0.99), (0.983, 0.99)],
            )
            if i % 7 == 1 and j != 4:
                p = centre + v * 0.96
                if g.carte.mesure(p.x, p.z, g.carte.v) < 3.15:
                    continue
                for l in range(7):
                    a = l * 2.39
                    q = p + X * (0.144 * cos(a)) + Z * (0.144 * sin(a))
                    feuille(
                        fleurs,
                        p,
                        q + Y * r.uniform(0.145, 0.458),
                        Y.cross(q - p) * 0.33,
                        "88ae68",
                    )
                fleurs.boule(
                    p + Y * 0.341, (0.083, 0.054, 0.084), "f8d989", PETALE, 6, 3
                )


def _rocher(g, o, p, w, h, e, a, r):
    # Recul des lits et joints de dissolution, bords arrondis par le ruissellement.
    u = X * cos(a) + Z * sin(a)
    v = Y.cross(u)
    angles = [k * tau / 10 + r.uniform(-0.082, 0.082) for k in range(10)]
    empreinte = [
        (u * (cos(t) * w) + v * (sin(t) * e)) * r.uniform(0.87, 1.05) for t in angles
    ]
    base = [p + t - Y * 0.39 for t in empreinte]
    for j, (k, y, ton) in enumerate(
        [
            (1.0, 0.16, "9ba694"),
            (0.964, 0.422, GRIS),
            (0.871, 0.48, "ede4c4"),
            (0.896, 0.523, "b3af9c"),
            (0.834, 0.823, SEL),
            (0.764, 0.94, CHAUX),
            (0.668, 1.0, "bfc593"),
        ]
    ):
        haut = [p + t * k + Y * (y * h + r.uniform(-0.036, 0.036)) for t in empreinte]
        for i in range(len(haut)):
            points = [base[i - 1], base[i], haut[i], haut[i - 1]]
            o.face(
                points, melange(ton, r.uniform(0.907, 1.051)), MOUSSE if j == 6 else ROC
            )
            g.appuis.face(points)
        base = haut
    for i in range(len(base)):
        t = [p + Y * h, base[i - 1], base[i]]
        o.face(t, "89974d", MOUSSE)
        g.appuis.face(t)
    if w >= 2.2 and p.x < 3905.0 and 6050.0 < p.z < 6110.0:
        import rives_craie

        rives_craie.corniche(g, p + Y * h, base)


def _faille(g, r):
    o = g.lot("RessautsCraie", "Terrasses")
    for j in range(5):
        x, z = 3886.0 - 0.49 * j, 6105.0 - j * 8.46
        y = [5.62, 8.51, 11.76, 16.79, 18.483][j]
        # Le front du lit se prolonge au-delà des vingt filets.
        for k in (-1, 0, 1):
            pres = j == 0 and k == 1
            p = g.sol(x + (3.535 if pres else 4.49) * k, z - 1.6, -1.7)
            _rocher(
                g,
                o,
                p,
                3.16 if pres else 3.966,
                y - p.y,
                5.494 if pres else 5.744,
                0.07 * k,
                r,
            )
    for s in (-1, 1):
        for i in range(11):
            x = 3885.0 + s * (7.6 + 1.528 * sin(0.63 * i) + 0.132 * i) - 0.15 * i
            z = 6103.0 - i * 4.62
            if g.carte.mesure(x, z, g.carte.v) < 5.11:
                continue
            p = g.sol(x, z, -1.18)
            h = max(r.uniform(2.6, 4.7), 6.674 + 1.441 * i + sin(i * 1.963) - p.y)
            _rocher(
                g, o, p, r.uniform(2.28, 3.64), h, r.uniform(3.21, 6.11), -0.379 * s, r
            )
    for i in range(38):
        x, z = 3880.0 - r.uniform(1.0, 11.0), 6103.0 - r.uniform(-13.0, 36.0)
        p = g.sol(x, z, -0.38)
        _rocher(
            g,
            o,
            p,
            r.uniform(0.62, 2.1),
            r.uniform(0.72, 2.17),
            r.uniform(0.72, 2.56),
            r.random(),
            r,
        )


def _filets(g, r):
    o = g.lot("FiletsArgent", "Terrasses")
    ecume = g.lot("EcumeArgent", "Terrasses")
    # Petits ressauts horizontaux suivis de chutes paraboliques. Les colonnes
    # de la seconde coordonnée UV donnent le temps de vol depuis la source.
    seuils = [
        (6068.0, 18.63),
        (6076.63, 16.98),
        (6085.52, 12.02),
        (6094.43, 8.767),
        (6102.95, 5.889),
        (6109.67, 4.984),
    ]
    for j in range(20):
        x0 = 3882.0 + j * 0.45
        x1 = 3883.25 + j * 0.337
        t0 = 0.0
        bord = None
        dernier = t0
        large = r.uniform(0.063, 0.243)
        for k, ((z, y), (v, h)) in enumerate(zip(seuils, seuils[1:])):
            temps = (2.0 * (y - h) / 9.81) ** 0.5
            duree = (v - z - 1.81) / 2.95
            for i in range(17):
                plat = i <= 5
                t = i / 5 if plat else (i - 5) / 11
                a = z + t * (v - z - 1.81) if plat else v - 1.81 + 1.81 * t
                b = y if plat else y - (y - h) * t * t
                phase = t0 + (t * duree if plat else duree + t * temps)
                x = x0 + (x1 - x0) * (a - 6068.0) / 41.67
                x += 0.114 * sin(a * 0.63 + j * 0.72) + 0.136 * cos(a * 0.237 + j)
                p = V((x, b + 0.076 * sin(0.742 * j) + 0.032 * sin(0.783 * a + j), a))
                w = (
                    large
                    * (1.0 + 0.281 * sin(0.397 * a + j))
                    * (1.0 if plat else 1.0 - 0.269 * t)
                )
                pair = [p - X * w, p + X * w]
                if bord and i > 0:
                    aa, bb = bord
                    o.face(
                        [aa, bb, pair[1], pair[0]],
                        "95e1d6" if j % 3 else "ebffff",
                        LIMBE,
                        uv=[(0.0, dernier), (1.0, dernier), (1.0, phase), (0.0, phase)],
                    )
                bord = pair
                dernier = phase
            t0 += temps + duree
            if k in (1, 2, 4):
                base = V((x, h + 0.165, v))
                for i in range(3):
                    q = base + X * r.uniform(-0.305, 0.287) + Z * r.uniform(-0.11, 0.76)
                    r0 = r.uniform(0.046, 0.181)
                    ecume.boule(q, (r0, r0 * 0.62, 0.337), "e5ffef", PETALE, 8, 5)


def installer(g):
    g.appuis = g.lot("AppuisCraie", "Contacts")
    _gours(g, Random(5508))
    _faille(g, Random(6110))
    _filets(g, Random(3889))
    spire_002.installer(g)
    import rives_craie

    rives_craie.installer(g)
    g.plan["cimes_spire"] = [list(t) for t in spire_002.sommets(g)]
