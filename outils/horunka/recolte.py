"""Tonneaux, corbeilles et pommes du verger. Un seul modèle de chaque, repris par le marché et les fermes."""

from math import cos, sin, pi, tau, sqrt
from random import Random

from maisons import OR, CHENE, NOYER, BOIS_BLOND, OMBRE
from maillage import Lot, V, X, Y, Z, FER, LAITON, GRAVURE, BOIS, PLEIN, FRUIT, rotation, melange
from instances import Serie
from ferronnerie import anneau


def fut(mat):
    m = Lot("Modele_Barrique", groupe="Pépinière")
    rng = Random(139)
    n = 21

    def bombage(h):
        return 0.438 - (h - 0.501) ** 2 * 0.302

    for i in range(n):
        centre = tau * i / n
        demi = pi / n - 0.0051
        u = rotation(centre)[0]
        ton = melange(CHENE, rng.uniform(0.661, 1.261))
        accroc = rng.uniform(-0.0021, 0.002)
        haut = rng.uniform(0.98, 1.006)
        m.fibres(u)

        def profil(h):
            r = bombage(h) + accroc
            return [
                Y * h + rotation(centre + a)[0] * (r - t)
                for a, t in [
                    (-demi, 0.033),
                    (-demi, 0.009),
                    (-demi + 0.014, 0.002),
                    (0.0, 0.0),
                    (demi - 0.014, 0.002),
                    (demi, 0.009),
                    (demi, 0.033),
                ]
            ]

        bas = profil(0.0)
        m.face(bas[::-1], ton, BOIS)
        for j in range(10):
            h0 = haut * j * 0.1
            h1 = haut * (j + 1) * 0.1
            sup = profil(h1)
            for k in range(7):
                t = (k + 1) % 7
                c = melange(ton, [0.531, 1.3, 1.0, 1.0, 1.263, 0.409, 0.598][k])
                largeur = [0.0, 0.022, 0.031, 0.087, 0.134, 0.142, 0.163, 0.279]
                m.face(
                    [bas[k], sup[k], sup[t], bas[t]],
                    c,
                    GRAVURE,
                    [
                        (h0, largeur[k] / 0.673),
                        (h1, largeur[k] / 0.673),
                        (h1, largeur[k + 1] / 0.673),
                        (h0, largeur[k + 1] / 0.673),
                    ],
                )
            bas = sup
        m.face(bas, melange(ton, 1.131), GRAVURE)
        if i % 3 == 0:
            # Petits clous à tête de laiton sur le couvercle.
            q = 0.296 * u + 0.958 * Y
            m.fut(q, q + 0.008 * Y, 0.008, 0.007, OR, LAITON, 8)
    for k, h in enumerate([0.067, 0.244, 0.718, 0.91]):
        demi = 0.034 if k in (0, 3) else 0.027
        for a, b, r0, r1 in [
            (-demi, -demi + 0.006, 0.004, 0.014),
            (-demi + 0.006, demi - 0.006, 0.014, 0.014),
            (demi - 0.006, demi, 0.014, 0.004),
        ]:
            m.fut(
                Y * (h + a),
                Y * (h + b),
                bombage(h + a) + r0,
                bombage(h + b) + r1,
                "555257",
                FER,
                42,
                False,
                0.091,
            )
        for i in range(12):
            u = rotation(tau * i / 12 + k * 0.17)[0]
            c = Y * h + (bombage(h) + 0.012) * u
            m.fut(c, c + 0.012 * u, 0.013, 0.008, "967350", LAITON, 8)
    # Fond encastré et tête des douelles au-dessus du couvercle.
    m.fut(0.932 * Y, 0.950 * Y, 0.349, 0.344, OMBRE, PLEIN, 40)
    for i in range(9):
        x0 = -0.339 + i * 0.0755
        a, b = x0 + 0.0007, x0 + 0.0748
        g, d = sqrt(max(0.0, 0.34**2 - a * a)), sqrt(max(0.0, 0.34**2 - b * b))
        h = rng.uniform(0.953, 0.96)
        m.fibres(X * a)
        m.face(
            [X * a + Y * h - Z * g, X * a + Y * h + Z * g, X * b + Y * h + Z * d, X * b + Y * h - Z * d],
            melange(BOIS_BLOND, rng.uniform(0.757, 1.022)),
            GRAVURE,
            [(0.0, 0.2), (2 * g, 0.2), (d + g, 0.32), (g - d, 0.32)],
        )
    m.fut(0.958 * Y - 0.134 * X, 0.973 * Y - 0.134 * X, 0.041, 0.039, NOYER, BOIS, 18)
    m.fut(0.971 * Y - 0.134 * X, 0.983 * Y - 0.134 * X, 0.026, 0.023, BOIS_BLOND, BOIS, 15)
    m.fut(-0.012 * Y, 0.029 * Y, 0.346, 0.34, OMBRE, PLEIN, 28)
    m.fut(0.498 * Y + 0.431 * X, 0.498 * Y + 0.453 * X, 0.039, 0.037, NOYER, GRAVURE, 16)
    m.finir(mat)


def panier(mat):
    m = Lot("Modele_Banne", groupe="Pépinière")
    rng = Random(660)

    def r(h):
        return 0.273 + 0.303 * h + 0.036 * sin(pi * h / 0.442)

    n = 30
    # Tissage alterné sur trente montants et deux brins de rive enroulés.
    m.fut(0.011 * Y, 0.36 * Y, 0.274, 0.379, NOYER, BOIS, 30)
    m.fut(0.351 * Y, 0.383 * Y, 0.387, 0.394, OMBRE, PLEIN, 30)
    for i in range(n):
        points = []
        for j in range(8):
            h = 0.014 + j * 0.06
            points.append(Y * h + rotation(tau * i / n + 0.076 * h)[0] * r(h))
        m.courbe(points, [0.011] * 8, melange(BOIS_BLOND, rng.uniform(0.726, 1.057)), GRAVURE, 6)
    for j in range(18):
        h = 0.027 + 0.0225 * j
        cible = []
        for i in range(4 * n + 1):
            t = tau * i / (4 * n)
            biais = 0.0145 * cos(t * n * 0.5 + pi * j)
            h1 = h + 0.0013 * cos(t * 6.0 + j * 0.177)
            cible.append(Y * h1 + rotation(t + 0.076 * h1)[0] * (r(h1) + biais))
        m.courbe(
            cible, [0.0112] * len(cible), melange("d29756", rng.uniform(0.742, 1.093)), GRAVURE, 5, False
        )
    for j in range(2):
        pts = []
        for i in range(217):
            t = tau * i / 216
            theta = 36 * t + j * pi
            q = rotation(t)[0] * (0.413 + 0.013 * cos(theta))
            pts.append(q + Y * (0.433 + 0.013 * sin(theta)))
        m.courbe(pts, [0.014] * len(pts), BOIS_BLOND if j == 0 else CHENE, GRAVURE, 7, False)
    anneau(m, 0.012 * Y, X, Z, 0.279, 0.017, CHENE, GRAVURE, 40)
    for s in (-1, 1):

        def manche(t):
            return s * (0.398 + 0.021 * sin(t)) * X + Z * cos(t) * 0.122 + Y * (0.374 + 0.171 * sin(t))

        pts = [manche(i * pi / 20) for i in range(21)]
        m.courbe(pts, [0.018] * len(pts), NOYER, GRAVURE, 8)
        pts = []
        for i in range(121):
            a = i * pi / 120
            v = Y * sin(a) + Z * cos(a)
            theta = 15 * tau * i / 120
            pts.append(manche(a) + 0.018 * (X * cos(theta) + v * sin(theta)))
        m.courbe(pts, [0.0066] * len(pts), BOIS_BLOND, GRAVURE, 5)
    m.finir(mat)


def pomme(mat):
    """Profil à cinq lobes et cœur rentrant. Axe local vertical, rayon unitaire."""
    m = Lot("Modele_Reinette", groupe="Pépinière")
    profil = [
        (0.002, -0.719),
        (0.298, -0.797),
        (0.463, -0.812),
        (0.662, -0.718),
        (0.804, -0.518),
        (0.919, -0.254),
        (0.981, 0.061),
        (0.999, 0.349),
        (0.924, 0.583),
        (0.741, 0.775),
        (0.552, 0.857),
        (0.344, 0.834),
        (0.203, 0.738),
        (0.09, 0.644),
        (0.003, 0.638),
    ]
    n = 22

    def point(t, k):
        r, y = profil[k]
        a = tau * t / n
        creux = cos(a * 5.0) * (0.018 + 0.056 * y**6)
        return rotation(a)[0] * r * (1.0 + creux) + Y * (y + 0.057 * cos(5.0 * a) * abs(y) ** 3 * r)

    def normale(t, k):
        return (
            (point(t, min(k + 1, len(profil) - 1)) - point(t, max(0, k - 1)))
            .cross(point(t + 1, k) - point(t - 1, k))
            .normalized()
        )

    for j in range(len(profil) - 1):
        for i in range(n):
            iso = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]
            ton = [
                melange("fffdf5", 0.491 + 0.471 * sin(pi * k / 14) + 0.087 * cos(t * tau / n))
                for t, k in iso
            ]
            m.face(
                [point(t, k) for t, k in iso],
                mat=FRUIT,
                uv=[(t / n, k / 14) for t, k in iso],
                vent=2.0,
                tons=ton,
                normales=[normale(t, k) for t, k in iso],
            )
    # La teinte d'instance sert à la peau seule. Le rameau reçoit sa propre couleur.
    m.finir(mat)
    m = Lot("Modele_Queue", groupe="Pépinière")
    m.courbe(
        [0.598 * Y, 0.874 * Y + 0.053 * X, 1.181 * Y + 0.163 * X], [0.057, 0.05, 0.034], NOYER, GRAVURE, 8
    )

    def feuille(t, s):
        return (
            Y * (0.942 + 0.218 * t + 0.121 * sin(pi * t) - 0.066 * abs(s) * sin(pi * t))
            + X * (0.083 + 0.723 * t)
            + Z * (0.244 * sin(pi * t) ** 0.762 * s - 0.114 * t)
        )

    for i in range(7):
        a, b = i / 7, (i + 1) / 7
        for s in (-1, 1):
            m.face(
                [feuille(a, 0), feuille(a, s), feuille(b, s), feuille(b, 0)],
                "719837" if s == 1 else "608735",
            )
    m.courbe([feuille(i / 6, 0) + 0.005 * Y for i in range(7)], [0.016] * 7, "b1bf4a", PLEIN, 5)
    m.finir(mat)


def provisions(mat):
    fut(mat)
    panier(mat)
    pomme(mat)


class Etal:
    """Rassemble les pièces de même type du même endroit pour le masquage par distance."""

    def __init__(self, m, depot):
        self.m = m
        self.depot = depot
        self.modeles = {}
        self.rng = Random(m.nom + "semis")

    def lot(self, modele, type_="recolte"):
        if modele not in self.modeles:
            self.modeles[modele] = Serie(self.depot, modele, self.m.nom, type_, self.m.centre, self.m.angle)
        return self.modeles[modele]

    def fut(self, p, s=1.0):
        p = V(p)
        u, y, v = rotation(self.rng.uniform(-pi, pi))
        self.lot("Barrique").poser(
            p, s * u, s * y, s * v, self.rng.choice(["fff8ea", "f4e3de", "ffe4d5", "e1cec2"])
        )
        self.m.obstacle(p + 0.5 * s * Y, (0.449 * s, s))

    def fruit(self, p, s=1.0, sol=False):
        rng = self.rng
        u, y, v = rotation(rng.uniform(-pi, pi))
        a = rng.uniform(-0.731, 0.736) if not sol else rng.uniform(-1.48, 1.48)
        y, v = y * cos(a) + v * sin(a), v * cos(a) - y * sin(a)
        u *= s
        y *= s * rng.uniform(0.91, 1.124)
        v *= s
        c = rng.choice(
            ["d52e1a", "b42f19", "ec421d", "e85b22", "ec7821", "d84713", "e03627", "ffc844", "eb2b27"]
        )
        self.lot("Reinette", "pommes").poser(p, u, y, v, c, (rng.random(), rng.random(), 0.0, 0.0))
        if rng.random() < 0.66:
            self.lot("Queue", "pommes").poser(p, u, y, v, "ffffff")

    def panier(self, p, s=1.0):
        rng = self.rng
        p = V(p)
        u, y, v = rotation(rng.uniform(-pi, pi))
        self.lot("Banne").poser(p, s * u, s * y, s * v, rng.choice(["fff7ea", "f7ddbc", "fff7d1"]))
        # Les rangées supérieures reposent dans les creux de la couche précédente.
        # L'écartement entre centres est celui d'une pomme d'une dizaine de cm.
        espacement = 0.102
        for couche, rayon in enumerate((0.338, 0.256, 0.127)):
            for ligne in range(-4, 5):
                for i in range(-5, 6):
                    x = espacement * (i + 0.5 * (ligne % 2) + 0.5 * (couche % 2))
                    z = espacement * ((ligne + 0.333 * (couche % 2)) * 0.8660254)
                    if x * x + z * z > rayon * rayon:
                        continue
                    h = 0.426 + couche * 0.079 + rng.uniform(-0.003, 0.003)
                    q = p + s * (
                        Y * h + u * (x + rng.uniform(-0.002, 0.002)) + v * (z + rng.uniform(-0.002, 0.002))
                    )
                    self.fruit(q, 0.054 * rng.uniform(0.942, 1.054) * s)
        self.m.obstacle(p + Y * 0.277 * s, (0.422 * s, 0.558 * s))
