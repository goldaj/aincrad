"""Les deux vergers du levant. Création de la V1, dans le repère local d'Urbus.

sites.cjs détermine les parcelles et leurs couronnements. implantations.csv
conserve chaque centre d'arbre et le diamètre de sa cime. Les choix de niveau,
la mécanique du pressoir et le matériel agricole sont propres à l’atelier.
Les fonctions de plan et de relief restent indépendantes de Blender.
"""

import csv
from math import cos, sin, tau
from random import Random

import numpy as np


CENTRE = (4380.0, 1960.0)
COUR = 3.14
# Centres XZ, direction des rangs, altitude du replat.
TERRASSES = ((4324.0, 2012.0, -0.23, 4.67), (4407.0, 1909.0, -0.14, 5.78))
PRESSOIR = (4393.0, 1954.0, 16.0, 11.0, -0.16)
HANGAR = (4368.0, 1974.0, 9.0, 7.0, 0.21)
VARIETES = 4
BLANC = "ffffff"
BOIS_BRUN = "694638"
BOIS_CLAIR = "b28050"
ACIER = "40444a"


def relief(est, sud, terrain, pistes):
    """Mettre en place les banquettes. Aucun changement de hauteur dans l’axe des pistes."""

    def rampe(a):
        t = np.clip(a, 0.0, 1.0)
        return t * t * (3.0 - 2.0 * t)

    j = slice(*sud.searchsorted([1840.0, 2080.0]))
    i = slice(*est.searchsorted([4250.0, 4490.0]))
    x, z = np.meshgrid(est[i].astype(float), sud[j].astype(float))
    h = terrain[j, i]
    d = pistes[j, i]
    respecter = rampe((d - 4.45) / 3.64)
    for a, b, angle, niveau in TERRASSES:
        u = (x - a) * cos(angle) + (z - b) * sin(angle)
        v = (z - b) * cos(angle) - (x - a) * sin(angle)
        # Extrémités en pente douce à pied, talus resserré sous le mur de soutènement.
        dehors = np.maximum((abs(u - 1) - 32.0) / 14.0, (abs(v + 2) - 19.9) / 8.7)
        pente = rampe(1.0 - dehors) * rampe((d - 5.55) / 6.95)
        socle = rampe((63.0 - np.hypot(u, v)) / 19.0) * respecter
        h += (COUR - h) * socle
        h += (niveau - h) * pente
    h += (COUR - h) * rampe((44.0 - np.hypot(x - CENTRE[0], z - CENTRE[1])) / 14.0) * respecter


def fruitiers():
    """Rayons et centres XZ dans l’ordre des six arbres de chaque rang."""
    from urbus_plan import DOSSIER

    with (DOSSIER / "implantations.csv").open("r", encoding="utf-8-sig", newline="") as src:
        liste = [
            (float(x) + 1000.0, float(z) + 3950.0, float(d) * 0.5)
            for genre, x, z, d, *_ in csv.reader(src)
            if genre == "arbre" and abs(float(x) - 3380.0) < 110 and abs(float(z) + 1990.0) < 110
        ]
    assert len(liste) == len(set(liste)) == 102
    return liste


def _fruit(o, p, e, r):
    """Pomme jaune à l’épaule orangée, creux central et queue."""
    from maillage import FRUIT, TRONC, Y, X, Z

    h = r.choice(("f0b52c", "ed9f2d", "e1ba32", "f4bf46"))
    bas = p - Y * e * 0.81
    haut = p + Y * e * 0.76
    cercle = []
    for i in range(6):
        a = tau * i / 6
        cercle.append(p + (X * cos(a) + Z * sin(a)) * e + Y * e * 0.14)
    for i, m in enumerate(cercle):
        q = cercle[i - 1]
        o.face([bas, q, m], mat=FRUIT, tons=["ac621b", h, h])
        o.face([haut, m, q], mat=FRUIT, tons=["ffe36c", h, h])
    o.fut(haut - Y * e * 0.05, haut + Y * e * 0.65, e * 0.096, e * 0.073, BOIS_BRUN, TRONC, n=4, cap=False)


def modeles(g):
    """Appeler à la construction de la banque des formes. Même ramure aux deux distances."""
    from maillage import X, Y, Z, TRONC, melange
    from urbus_flore import couronne, feuille

    for j in range(VARIETES):
        r = Random(640921 + j)
        o = g.modele("BosquetVerger" + str(j))
        loin = g.modele("CimeVerger" + str(j))
        ecorce = ("684735", "785947", "72503c", "543d36")[j]
        vert = ("789c46", "83a943", "688f39", "96ad48")[j]
        axe = [-Y * 0.37, Y * 0.19, Y * 0.93 + X * 0.082, Y * 1.72 - X * 0.084 + Z * 0.046, Y * 2.35 + Z * 0.13]
        for lot in (o, loin):
            lot.courbe(axe, [0.32, 0.257, 0.206, 0.167, 0.112], ecorce, TRONC, n=8 if lot == o else 5)
        for k in range(5):
            a = tau * k / 5 + j
            u = X * cos(a) + Z * sin(a)
            o.courbe(
                [Y * 0.46, u * 0.29 + Y * 0.114, u * 0.728 - Y * 0.139],
                [0.098, 0.091, 0.022],
                ecorce,
                TRONC,
                n=4,
                cap=False,
            )
        for k in range(9):
            a = k * 2.399 + j * 0.714 + r.uniform(-0.21, 0.21)
            u = X * cos(a) + Z * sin(a)
            w = u.cross(Y)
            d = r.uniform(1.37, 1.64) if k < 6 else r.uniform(0.37, 0.87)
            base = axe[3 if k < 5 else 4]
            h = (2.84 if k < 6 else 3.78) + r.uniform(-0.18, 0.27) + (0.18 if j == 2 else 0)
            p = u * d + Y * h
            coude = base.lerp(p, 0.61) + u * 0.28 + w * r.uniform(-0.17, 0.17) - Y * 0.14
            ton = melange(vert, 0.92 + 0.165 * k / 8 + 0.155 * sin(a))
            port = (1.03 if k < 6 else 1.14, 0.85 + 0.117 * sin(k + j), 0.99)
            for lot in (o, loin):
                lot.courbe([base, coude, p], [0.111, 0.072, 0.021], ecorce, TRONC, n=5 if lot == o else 3, cap=False)
                couronne(lot, p, a, port, ton, j + k, lot == o)
            for s in (-1, 1):
                q = p + w * (s * 0.63) + u * 0.27 - Y * 0.34
                o.fut(coude, q, 0.039, 0.014, ecorce, TRONC, n=4, cap=False)
                couronne(o, q, a, (0.425, 0.39, 0.353), melange(ton, 1.05), k + s, False)
                for f in range(3):
                    t = q + u * 0.247 - Y * 0.09 + w * (0.095 * (f - 1))
                    feuille(o, t, t + u * 0.342 + w * 0.14 * (f - 1) - Y * r.uniform(0.01, 0.22), w * 0.092, ton)
                if k < 7 and (k + s + j) % 3:
                    taille = r.uniform(0.107, 0.141)
                    centre = q - Y * (0.298 + taille)
                    o.fut(q, centre + Y * taille, 0.013, 0.008, ecorce, TRONC, n=4, cap=False)
                    _fruit(o, centre, taille, r)


def _vergers(g):
    from maillage import Y

    for i, (x, z, rayon) in enumerate(fruitiers()):
        p = g.sol(x, z) - Y * 0.047
        e = rayon / 2.805
        h = 0.975 + 0.088 * sin(i * 7.11) + 0.133 * (e - 1.0)
        nom = "BosquetVerger" + str((i * 3 + i // 6 + i // 17) % VARIETES)
        g.poser(nom, p, i * 2.399, (e, h, e))
        g.appuis.fut(p - Y * 0.38, p + Y * 2.33 * h, 0.296 * e, 0.153 * e, BLANC, n=6)
        if i // 6 % 3 == 0:
            a = TERRASSES[int(i >= 54)][2]
            t = g.sol(x + 2.0 * (cos(a) - sin(a)), z + 2.0 * (cos(a) + sin(a)))
            g.poser("HerbesLupin" + str(i % 2), t - Y * 0.051, 1.71 * i, 0.83 + 0.17 * cos(i))


def _murets(g):
    from maillage import ROC, V, Y, rotation, melange

    o = g.lot("VergerMurets", "Verger")
    r = Random(33801990)
    for x, z, a, y in TERRASSES:
        u, _, w = rotation(a)
        for b in (-25.0, 21.0):
            p = V((x, y, z)) + w * b - u * 33.0
            pas = 68.0 / 42

            def coupe(k, centre=p, direction=u, large=w):
                m = centre + direction * (pas * k)
                h = g.sol(m.x, m.z).y
                haut = max(h + 0.67, y + 0.388) + 0.043 * sin(k * 2.72)
                return [
                    m + Y * (niveau - m.y) + large * ecart
                    for niveau, ecart in ((h - 1.0, -0.56), (haut, -0.495), (haut, 0.495), (h - 1.0, 0.56))
                ]

            ancien = coupe(0)
            for k in range(42):
                fin = coupe(k + 1)
                for m in range(3):
                    g.appuis.face([ancien[m], ancien[m + 1], fin[m + 1], fin[m]])
                if k == 0:
                    g.appuis.face(ancien[::-1])
                if k == 41:
                    g.appuis.face(fin)
                haut = ancien[1].lerp(fin[1], 0.5).y
                bas = min(ancien[0].y, fin[0].y)
                centre = p + u * (pas * (k + 0.5))

                def poser(local, alt, wid, h, prof, ton, axe, origine=centre):
                    q = origine + u * local + Y * (alt - origine.y)
                    o.bloc(q, (wid, h, prof), ton, ROC, rotation(axe))

                poser(0.0, (bas + haut) * 0.5 - 0.091, pas + 0.008, haut - bas - 0.193, 0.863, "715842", a)
                for n in range(2):
                    couleur = melange(r.choice(("b29a75", "ae805c", "c69d74", "ab8d65")), r.uniform(0.82, 1.151))
                    poser(
                        (n - 0.5) * pas * 0.5,
                        haut - 0.632,
                        pas * 0.498,
                        r.uniform(0.824, 0.927),
                        r.uniform(0.941, 1.074),
                        couleur,
                        a + r.uniform(-0.042, 0.042),
                    )
                o.taille_douce(
                    centre + Y * (haut - centre.y - 0.108),
                    (pas * 0.997, 0.225, 1.062),
                    r.choice(("cab38d", "ddc297", "bd9d78", "c4ae88")),
                    ROC,
                    rotation(a + 0.02 * sin(k)),
                    0,
                    0.064,
                )
                ancien = fin


class _Auvent:
    def __init__(self, g, emprise, nom):
        from maillage import V, rotation

        x, z, self.largeur, self.profondeur, self.angle = emprise
        self.axes = rotation(self.angle)
        self.u, self.y, self.w = self.axes
        self.base = V((x, COUR + 0.073, z))
        self.o = g.lot(nom, "Verger")
        self.c = g.appuis

    def p(self, x, h, z):
        return self.base + self.u * x + self.y * h + self.w * z

    def bloc(self, x, h, z, dims, ton, mat, appui=False):
        q = self.p(x, h, z)
        self.o.bloc(q, dims, ton, mat, self.axes)
        if appui:
            self.c.bloc(q, dims, BLANC, axes=self.axes)

    def lien(self, a, b, d, ton, mat, appui=False):
        u, v = self.p(*a), self.p(*b)
        self.o.poutre(u, v, d, ton, mat)
        if appui:
            self.c.poutre(u, v, d, BLANC)


def _charpente(a, tuile):
    from maillage import BLOC, BOIS, FER, GRÈS, LAITON, LAMPE, Y

    x, z = a.largeur * 0.5 - 0.79, a.profondeur * 0.5 - 0.79
    h = 3.78 if tuile else 2.92
    pas = 3 if tuile else 2
    # Socle surbaissé et bord de pierre traversable par les quatre côtés.
    a.bloc(0.0, -0.142, 0.0, (2 * x + 1.12, 0.284, 2 * z + 1.12), "bea888" if tuile else "a88a64", BLOC, True)
    for s in (-1, 1):
        a.bloc(0.0, -0.077, s * (z + 0.561), (2 * x + 1.074, 0.136, 0.075), "8e785d", GRÈS)
        a.bloc(0.0, h - 0.254, s * z, (2 * x + 0.83, 0.317, 0.259), BOIS_BRUN, BOIS, True)
    for i in range(pas + 1):
        k = x * (2 * i / pas - 1)
        a.bloc(k, h - 0.13, 0.0, (0.246, 0.293, 2 * z + 0.965), "936039", BOIS, True)
        for s in (-1, 1):
            t = s * z
            a.bloc(k, 0.182, t, (0.561, 0.364, 0.561), "9e8468", GRÈS, True)
            a.bloc(k, 0.389, t, (0.611, 0.115, 0.611), "d8bd8b", GRÈS)
            a.bloc(k, (h + 0.24) * 0.5, t, (0.319, h - 0.562, 0.319), BOIS_BRUN, BOIS, True)
            for y in (0.525, h - 0.492):
                a.bloc(k, y, t, (0.344, 0.116, 0.344), ACIER, FER)
                for dx in (-0.092, 0.092):
                    a.o.fut(
                        a.p(k + dx, y, t + s * 0.165),
                        a.p(k + dx, y, t + s * 0.192),
                        0.033,
                        0.019,
                        "c69e64",
                        LAITON,
                        n=6,
                    )
            a.lien((k, h - (1.11 if tuile else 0.618), t), (k, h - 0.166, t - s * 1.15), 0.166, "825337", BOIS, True)
            for e in (-1, 1):
                if abs(k + e * 1.011) < x:
                    a.lien(
                        (k, h - (1.071 if tuile else 0.655), t),
                        (k + e * 1.18, h - 0.25, t),
                        0.168,
                        "a66d43",
                        BOIS,
                        True,
                    )
        # Lumignon prisonnier de deux ferrures, au-dessus du regard.
        if tuile and 0 < i < pas:
            q = a.p(k, h - 0.808, z - 0.896)
            a.o.fut(q + Y * 0.23, q + Y * 0.691, 0.021, 0.021, ACIER, FER, n=5)
            a.o.fut(q - Y * 0.144, q + Y * 0.178, 0.127, 0.148, "ffca75", LAMPE, n=6)
            for d in (-1, 1):
                a.o.fut(q + Y * (0.162 * d), q + Y * (0.258 * d), 0.181, 0.061, ACIER, FER, n=6)
    return h


def _couverture(a, h, tuile):
    """Quatre pans à croupes de la V1. La sous-face reste lisible depuis la table."""
    from maillage import BOIS, CHAUME, FER, GRÈS, TUILE, Y, melange

    x, z = a.largeur * 0.5, a.profondeur * 0.5
    faite = x - min(a.largeur * 0.29, a.profondeur * 0.39)
    montee = 3.14 if tuile else 2.09
    ep = 0.234 if tuile else 0.318
    mat = TUILE if tuile else CHAUME
    ton = "bc5634" if tuile else "c59e55"
    f = a.p(faite, h + montee, 0.0)
    t = a.p(-faite, h + montee, 0.0)
    angles = [a.p(-x, h, -z), a.p(-x, h, z), a.p(x, h, z), a.p(x, h, -z)]
    tetes = [t, t, f, f]
    for i, q in enumerate(angles):
        p = angles[i - 1]
        depart, r = tetes[i - 1], tetes[i]
        dessus = [p, q, r] if i % 2 else [p, q, r, depart]
        dessous = [v - Y * ep for v in reversed(dessus)]
        # Les pans ne sont pas subdivisés dans le plan des contacts.
        a.o.face(dessous, BOIS_BRUN, BOIS)
        for pan in (dessus, dessous, [q, p, p - Y * ep, q - Y * ep]):
            a.c.face(pan)
        a.o.face([q, p, p - Y * ep, q - Y * ep], "824a30" if tuile else "8a6734", mat)
        a.o.poutre(p - Y * ep, q - Y * ep, 0.128, BOIS_BRUN, BOIS)
        a.o.poutre(q, r, 0.167, "ad482c" if tuile else "78563e", mat)
        a.o.poutre(q - Y * (ep + 0.018), r - Y * (ep + 0.018), 0.191, "975f3e", BOIS)
        n = 13 if tuile else 6
        for j in range(n):
            b, c = p.lerp(depart, j / n), q.lerp(r, j / n)
            e, d = p.lerp(depart, (j + 1) / n), q.lerp(r, (j + 1) / n)
            pan = [b, c, d] if i % 2 and j + 1 == n else [b, c, d, e]
            a.o.face(pan, melange(ton, 1.0 + 0.121 * sin(i + 4.5 * j)), mat)
            a.o.poutre(b, c, 0.053 if tuile else 0.084, "8d4127" if tuile else "95713b", mat)
        for j in range(1, 7 if i % 2 else 13):
            m = j / (7 if i % 2 else 13)
            a.o.poutre(p.lerp(q, m) - Y * ep, depart.lerp(r, m) - Y * ep, 0.096, "855638", BOIS)
    a.o.fut(t, f, 0.204, 0.204, "9e462b" if tuile else "96713f", mat, n=9)
    for j in range(-1, 2):
        k = faite * j * 0.904
        a.lien((k, h + 0.08, 0), (k, h + montee - 0.17, 0), 0.205, BOIS_BRUN, BOIS)
        a.lien((k, h + 0.06, -z + 0.23), (k, h + montee - 0.22, 0), 0.172, "8d5c3c", BOIS)
        a.lien((k, h + 0.06, z - 0.23), (k, h + montee - 0.22, 0), 0.172, "8d5c3c", BOIS)
        a.bloc(k, h + 0.047, 0, (0.185, 0.169, z * 2 - 0.351), BOIS_BRUN, BOIS)
    # La petite souche du dessin devient une prise d'air, sans foyer sous la paille.
    k, d = a.largeur * 0.24, -a.profondeur * 0.3
    y = h + montee * 0.4
    a.bloc(k, y + 0.478, d, (0.773, 1.411, 0.774), "caad87", GRÈS, True)
    a.bloc(k, y + 1.18, d, (0.968, 0.127, 0.923), BOIS_BRUN, BOIS)
    a.bloc(k, y + 1.319, d, (0.674, 0.194, 0.669), ACIER, FER)
    a.bloc(k, y + 1.492, d, (1.0, 0.165, 0.966), "ad6143", TUILE, True)


def _cuve(o, c, p, r, h, ouverte=False):
    """Douelles, feuillards et fond des neuf tonneaux de la cour."""
    from maillage import BOIS, FER, Y, X, Z

    c.fut(p, p + Y * h, r * 0.978, r * 0.978, BLANC, n=9)
    profil = [(0.0, 0.864), (0.19, 0.934), (0.53, 1.0), (0.84, 0.923), (1.0, 0.859)]
    for (a, e), (b, f) in zip(profil, profil[1:]):
        o.fut(p + Y * h * a, p + Y * h * b, r * e, r * f, "98623c", BOIS, n=11, cap=False, nuance=0.134)
    for i, t in enumerate((0.112, 0.47, 0.894)):
        y = h * t
        largeur = r * (1.027 if i == 1 else 0.928)
        o.fut(p + Y * (y - 0.039), p + Y * (y + 0.038), largeur, largeur, ACIER, FER, n=11, cap=False)
    if ouverte:
        o.fut(p + Y * h, p + Y * h * 0.143, r * 0.806, r * 0.829, "5f3c2a", BOIS, n=11, cap=False)
    fond = p + Y * h * (0.134 if ouverte else 0.989)
    o.fut(fond - Y * 0.014, fond, r * 0.855, r * 0.86, "bc874f", BOIS, n=11)
    for i in range(11):
        u = Z * cos(tau * i / 11) + X * sin(tau * i / 11)
        o.poutre(p + u * r * 0.864, p + u * r * 0.996 + Y * h * 0.53, 0.012, BOIS_BRUN, BOIS)
        o.poutre(p + u * r * 0.996 + Y * h * 0.53, p + u * r * 0.859 + Y * h, 0.012, BOIS_BRUN, BOIS)
    o.fut(p + Y * (h - 0.034), p + Y * h, 0.896 * r, 0.897 * r, BOIS_BRUN, BOIS, n=11, cap=False)
    for i in range(11):
        u = Z * cos(tau * i / 11) + X * sin(tau * i / 11)
        v = Z * cos(tau * (i + 1) / 11) + X * sin(tau * (i + 1) / 11)
        s = p + Y * h
        o.face([s + u * r * 0.897, s + v * r * 0.897, s + v * r * 0.806, s + u * r * 0.806], BOIS_CLAIR, BOIS)


def _casier(a, x, z, r, fruits=True, niveau=0.0):
    from maillage import BOIS, Y

    a.bloc(x, niveau + 0.062, z, (1.18, 0.117, 0.764), BOIS_BRUN, BOIS)
    a.c.bloc(a.p(x, niveau + 0.243, z), (1.2, 0.486, 0.775), BLANC, axes=a.axes)
    for s in (-1, 1):
        for t in (-1, 1):
            a.bloc(x + 0.552 * s, niveau + 0.273, z + 0.34 * t, (0.067, 0.439, 0.069), "99623b", BOIS)
        for i in range(3):
            y = niveau + 0.176 + i * 0.126
            a.bloc(x, y, z + s * 0.373, (1.21, 0.097, 0.031), BOIS_CLAIR, BOIS)
            a.bloc(x + s * 0.586, y, z, (0.034, 0.097, 0.71), "9e6d44", BOIS)
    if fruits:
        a.bloc(x, niveau + 0.247, z, (1.11, 0.255, 0.694), "ac7729", BOIS)
        for i in range(6):
            for j in range(4):
                p = a.p(x - 0.452 + i * 0.18 + r.uniform(-0.015, 0.015), niveau + 0.409, z - 0.24 + j * 0.16)
                _fruit(a.o, p + Y * r.uniform(-0.013, 0.051), r.uniform(0.087, 0.114), r)


def _mecanisme(a):
    """Pressoir à vis et plateau de collecte. Le jus s'écoule sur le côté sud."""
    from maillage import BOIS, FER, LAITON, GRÈS, Y

    o, c = a.o, a.c
    q = a.p(0.22, 0, -0.43)
    # Large traverse bloquée par deux montants. On peut tourner autour du bâti.
    for s in (-1, 1):
        x = 0.22 + 1.236 * s
        a.bloc(x, 0.149, -0.43, (0.557, 0.298, 2.218), "8e785b", GRÈS, True)
        a.bloc(x, 1.749, -0.43, (0.396, 3.012, 0.471), BOIS_BRUN, BOIS, True)
        for t in (-1, 1):
            a.lien((x, 0.264, -0.43 + 0.936 * t), (x, 1.032, -0.43 + t * 0.175), 0.198, BOIS_CLAIR, BOIS, True)
        for h in (0.468, 2.778, 3.093):
            a.bloc(x, h, -0.43, (0.451, 0.099, 0.515), ACIER, FER)
            for t in (-1, 1):
                o.fut(a.p(x, h, -0.43 + t * 0.249), a.p(x, h, -0.43 + t * 0.294), 0.061, 0.045, "cd995b", LAITON, n=8)
        a.bloc(0.22, 0.418, -0.43 + s * 0.618, (2.353, 0.669, 0.236), BOIS_BRUN, BOIS, True)
    a.bloc(0.22, 2.928, -0.43, (3.386, 0.365, 0.424), "815335", BOIS, True)
    a.bloc(0.22, 0.728, -0.43, (2.235, 0.202, 2.175), "845439", BOIS, True)
    o.fut(q + Y * 0.826, q + Y * 0.919, 1.061, 1.048, "ab7546", BOIS, n=20)
    # Corbeille de bois ajourée, cerclée de fer. Les douelles gardent un jour fin.
    for i in range(24):
        t = tau * i / 24
        u, w = a.u * cos(t) + a.w * sin(t), a.w * cos(t) - a.u * sin(t)
        o.bloc(
            q + Y * 1.337 + u * 0.823,
            (0.092, 0.881, 0.198),
            ("94582f", "bd8247", "a67244", "8d5b3b")[i % 4],
            BOIS,
            (u, Y, w),
        )
    for h in (1.061, 1.604):
        o.fut(q + Y * (h - 0.059), q + Y * (h + 0.059), 0.885, 0.885, ACIER, FER, n=24, cap=False)
    for h, r, e, ton, mat in (
        (1.694, 0.763, 0.107, "86532d", BOIS),
        (1.794, 0.564, 0.153, BOIS_CLAIR, BOIS),
        (1.932, 0.328, 0.169, ACIER, FER),
        (2.414, 0.247, 0.249, "95542f", BOIS),
        (2.675, 0.274, 0.134, ACIER, FER),
    ):
        o.fut(q + Y * h, q + Y * (h + e), r, r, ton, mat, n=12)
    c.fut(q + Y * 0.811, q + Y * 1.812, 0.925, 0.89, BLANC, n=12)
    o.fut(q + Y * 1.958, q + Y * 3.442, 0.147, 0.147, "664331", BOIS, n=10)
    c.fut(q + Y * 1.751, q + Y * 3.441, 0.216, 0.193, BLANC, n=8)
    for y, pas in ((2.024, 4), (2.639, 7)):
        filet = []
        for i in range(12 * pas + 1):
            t = tau * i / 12
            filet.append(q + Y * (y + 0.00784 * i) + (a.u * cos(t) + a.w * sin(t)) * 0.153)
        o.courbe(filet, 0.027, "bc8650", BOIS, n=5, cap=False)
    bras = q + Y * 2.554
    d = (a.w + a.u * 0.289).normalized()
    o.fut(bras - d * 1.938, bras + d * 1.938, 0.076, 0.067, "9f623f", BOIS, n=9)
    c.fut(bras - d * 1.937, bras + d * 1.937, 0.077, 0.077, BLANC, n=6)
    for s in (-1, 1):
        o.fut(bras + s * d * 1.753, bras + s * d * 1.948, 0.081, 0.099, ACIER, FER, n=8)
    # Bec taillé dans un tronc, au-dessus du baquet bas.
    for s in (-1, 0, 1):
        a.lien(
            (0.22 + s * 0.095, 0.898 + abs(s) * 0.074, 0.44),
            (0.22 + s * 0.095, 0.746 + abs(s) * 0.074, 1.324),
            0.09,
            BOIS_CLAIR,
            BOIS,
            True,
        )
    _cuve(o, c, a.p(0.22, 0, 1.459), 0.406, 0.527, True)


def _hangar(a, r):
    """Claies de séchage et claustra au sud. La face nord reste ouverte vers le pressoir."""
    from maillage import BOIS, FER

    for i in range(16):
        a.bloc(-3.534 + i * 0.472, 1.18, 2.691, (0.362, 2.294, 0.096), BOIS_CLAIR if i % 3 else "90593b", BOIS)
    a.c.bloc(a.p(0, 1.176, 2.69), (7.423, 2.327, 0.099), BLANC, axes=a.axes)
    for x in (-2.916, 2.916):
        for z in (-1.669, 0.091, 1.851):
            a.bloc(x, 1.032, z, (0.11, 2.064, 0.117), BOIS_BRUN, BOIS, True)
        for k in range(4):
            h = 0.147 + k * 0.489
            a.bloc(x, h, 0.091, (0.872, 0.068, 3.632), BOIS_CLAIR, BOIS, True)
            for s in (-1, 1):
                a.bloc(x + s * 0.423, h + 0.045, 0.091, (0.047, 0.17, 3.67), BOIS_BRUN, BOIS)
            for n in range(7):
                a.bloc(x, h + 0.064, -1.431 + n * 0.495, (0.774, 0.052, 0.044), "895b3e", BOIS)
    for x in (-1.263, 0.08, 1.397):
        _casier(a, x, 1.821, r, False)
        if x < 0:
            _casier(a, x, 1.821, r, False, 0.503)
    # Échelle de cueillette appuyée sur le côté ouest.
    for x in (-3.908, -3.324):
        a.lien((x, 0.034, -1.934), (x, 2.415, -1.411), 0.074, BOIS_BRUN, BOIS, True)
    for k in range(7):
        a.bloc(-3.616, 0.28 + 0.317 * k, -1.886 + 0.07 * k, (0.589, 0.047, 0.093), BOIS_CLAIR, BOIS)
    a.bloc(-3.616, 2.417, -1.415, (0.741, 0.054, 0.116), ACIER, FER)


def installer(g):
    """Dans le secteur du levant, à la suite du modelé et avec les appuis déjà ouverts."""
    from maillage import BOIS

    _murets(g)
    _vergers(g)
    r = Random(169043)
    pressoir = _Auvent(g, PRESSOIR, "VergerPressoir")
    hangar = _Auvent(g, HANGAR, "VergerHangar")
    for a, tuile in ((pressoir, True), (hangar, False)):
        _couverture(a, _charpente(a, tuile), tuile)
    _mecanisme(pressoir)
    for k in range(9):
        x, z = CENTRE[0] + 8 + 1.16 * k, CENTRE[1] + 3 + (k % 2)
        _cuve(pressoir.o, g.appuis, g.sol(x, z), 0.536, 0.847 + 0.223 * r.random())
    # Les réserves se concentrent sur le long pan à l'écart de la table.
    for k in range(5):
        _casier(pressoir, k * 1.285 - 4.817, -3.574, r, k != 3)
    _casier(pressoir, -0.962, -3.574, r, True, 0.499)
    for k in range(4):
        _cuve(pressoir.o, g.appuis, pressoir.p(5.925, 0.0, 0.782 + k * 1.09), 0.474, 0.921 + k * 0.059)
    pressoir.bloc(5.792, 0.871, -2.62, (1.414, 0.154, 2.372), BOIS_CLAIR, BOIS, True)
    for x in (5.321, 6.311):
        for z in (-3.531, -1.793):
            pressoir.bloc(x, 0.403, z, (0.122, 0.806, 0.133), BOIS_BRUN, BOIS, True)
    _casier(pressoir, 5.793, -3.181, r, True, 0.955)
    _hangar(hangar, r)
    import finition_levant
    finition_levant.recolte(g, hangar, pressoir)
    finition_levant.lisieres(g)
