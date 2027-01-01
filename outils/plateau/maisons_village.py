"""Habitations, métiers et lieux publics du hameau, dans le sens de l'entrée.

La description des pièces relève du projet. Les repères attestés et leurs
limites sont consignés dans docs/horunka/interieurs.md.
"""

from math import cos, sin, pi, tau

from etable import bottes, roue, harnais, FANES
from maillage import (
    Y,
    BOIS,
    BLOC,
    ÉTOFFE,
    GRÈS,
    LAITON,
    ÉMAIL,
    CUIVRE,
    FER,
    FEU,
    TERRE,
    GRAVURE,
    FRUIT,
    PATE,
    TOILE,
    CHAUME,
    rotation,
    melange,
)
from ornements_logis import tapis as tisser
from maisons import CHENE, NOYER, LIN, OR
from mobilier_logis import Poste, NOIR, MIEL, CLAIR, VERT, INDIGO, ROUGE, VERNIS

ACIER = "adbfcb"
FEUILLE = ("396844", "72a24e", "508047", "568a51", "87b358")
POMME = ("c83f2b", "ec7d39", "eab940", "c85730", "97b944")


class Artisan(Poste):
    """Petit outillage commun. Les profils tournés vont du pied à l'intérieur du col."""

    def tour(self, q, profil, ton, mat=ÉMAIL, n=20):
        axe = self.p(*q)
        directions = [cos(tau * i / n) * self.u + sin(tau * i / n) * self.v for i in range(n)]
        for (h, r), (y, s) in zip(profil, profil[1:]):
            if abs(y - h) > 0.00001 and y > h:
                self.m.fut(axe + h * Y, axe + y * Y, r, s, ton, mat, n, False, angle=pi / 2 - self.angle)
            else:
                # Le rebord horizontal et la paroi interne ont des normales opposées au flanc.
                for i, a in enumerate(directions):
                    b = directions[(i + 1) % n]
                    self.m.face(
                        [axe + h * Y + r * a, axe + y * Y + s * a, axe + y * Y + s * b, axe + h * Y + r * b],
                        ton,
                        mat,
                    )
        y, s = profil[-1]
        self.m.face([axe + y * Y + s * a for a in reversed(directions)], ton, mat)

    def poterie(self, x, h, z, t, ton, modele=0):
        points = [
            [
                (0, 0.18),
                (0.07, 0.20),
                (0.29, 0.387),
                (0.56, 0.382),
                (0.8, 0.19),
                (0.95, 0.18),
                (1, 0.233),
                (1, 0.19),
                (0.8, 0.149),
                (0.64, 0.165),
            ],
            [
                (0, 0.22),
                (0.075, 0.266),
                (0.35, 0.323),
                (0.62, 0.27),
                (0.77, 0.105),
                (0.95, 0.105),
                (1, 0.14),
                (1, 0.102),
                (0.7, 0.077),
            ],
            [
                (0, 0.34),
                (0.1, 0.34),
                (0.34, 0.56),
                (0.78, 0.667),
                (0.956, 0.827),
                (1, 0.81),
                (1, 0.736),
                (0.79, 0.617),
                (0.31, 0.433),
                (0.18, 0.28),
            ],
        ][modele]
        self.tour((x, h, z), [(a * t, b * t) for a, b in points], ton, TERRE if ton == "c77f58" else ÉMAIL, 24)
        if ton == "c77f58":
            return
        for index in (2, 4, 5 if modele == 2 else 6):
            a, r = points[index]
            c, b = points[index - 1]
            dr = (b - r) * 0.032 / (a - c)
            p = self.p(x, h + a * t, z)
            self.m.fut(
                p - Y * t * 0.032,
                p,
                (r + dr + 0.005) * t,
                (r + 0.005) * t,
                LIN if index == 2 else OR,
                ÉMAIL,
                24,
                False,
            )
        if modele == 0:
            for s in (-1, 1):
                points = [
                    self.p(x + s * r * t, h + y * t, z)
                    for r, y in (
                        (0.172, 0.847),
                        (0.327, 0.871),
                        (0.439, 0.762),
                        (0.452, 0.581),
                        (0.344, 0.394),
                    )
                ]
                self.m.courbe(points, 0.037 * t, ton, ÉMAIL, 9, lisser=True)

    def feuille(self, p, vec, larg, ton=None):
        u = (vec.cross(self.v - 0.61 * Y)).normalized() * larg
        c = p + vec * 0.46
        v = Y * larg * 0.387
        ton = ton or self.r.choice(FEUILLE)
        for s in (-1, 1):
            t = melange(ton, 1.14 if s > 0 else 0.87)
            for tri in ([p, c + u * s, c + v], [c + v, c + u * s, p + vec]):
                self.m.face(tri, t, FRUIT)
                self.m.face(tri[::-1], t, FRUIT)

    def fruit(self, p, t=0.054):
        self.m.boule(p, (t, t * 0.89, t), self.r.choice(POMME), FRUIT, 10, 6)
        bout = p + Y * t * 1.35 + self.u * t * 0.17
        self.m.fut(p + Y * t * 0.74, bout, t * 0.068, t * 0.033, NOYER, BOIS, 6)
        if self.r.random() < 0.54:
            self.feuille(bout - 0.16 * t * Y, (self.v + self.u * self.r.uniform(-1, 1)) * t * 0.81, 0.24 * t)

    def cueillette(self, x, h, z, grande=False):
        w, d = (1.174, 0.711) if grande else (0.673, 0.502)
        self.bois((x, h + 0.034, z), (w, 0.066, d), CHENE, BOIS, 0)
        self.bois((x, h + 0.11, z), (w - 0.063, 0.14, d - 0.064), "963121", FRUIT)
        for s in (-1, 1):
            for i in range(3):
                y = h + 0.045 + 0.088 * i
                self.bois(
                    (x, y, z + s * d / 2), (w + 0.04, 0.074, 0.032), MIEL if i == 2 else CHENE, BOIS, 0, 0.005
                )
                self.bois((x + s * w / 2, y, z), (0.032, 0.074, d), MIEL, BOIS, 2, 0.005)
            for t in (-1, 1):
                self.bois(
                    (x + s * (w / 2 - 0.034), h + 0.146, z + t * (d / 2 - 0.03)),
                    (0.052, 0.292, 0.056),
                    NOYER,
                    BOIS,
                )
        for i in range(int(w / 0.119)):
            for j in range(int(d / 0.12)):
                u = x + (i - (int(w / 0.119) - 1) * 0.5) * 0.117
                v = z + (j - (int(d / 0.12) - 1) * 0.5) * 0.111
                self.fruit(self.p(u, h + self.r.uniform(0.196, 0.237), v))
                if (i + j) % 3 == 1 and i * j > 0:
                    self.fruit(self.p(u - 0.058, h + 0.297, v - 0.054), 0.057)

    def fleurs(self, x, h, z, ton, herbes=False):
        self.poterie(x, h, z, 0.252, ton, 2)
        for k in range(14 if herbes else 9):
            a = k * 2.39
            u = self.u * cos(a) + self.v * sin(a)
            t = self.r.uniform(0.261, 0.471)
            p = self.p(x, h + 0.173, z) + u * 0.089
            q = p + Y * t + u * self.r.uniform(0.038, 0.235)
            if herbes:
                self.feuille(p, q - p, 0.058)
            else:
                self.m.fut(p, q, 0.007, 0.004, "3a6e39", FRUIT, 5)
                for s in (-1, 1):
                    self.feuille(
                        p.lerp(q, 0.51 + 0.156 * s), u * 0.116 + s * 0.08 * u.cross(Y) + 0.083 * Y, 0.044
                    )
                teinte = self.r.choice(("ffdb85", "ffd061", "fbefda", "df8c4d"))
                for i in range(5):
                    r = q + 0.041 * (self.u * cos(i * tau / 5) + self.v * sin(i * tau / 5))
                    self.m.boule(r, (0.031, 0.02, 0.031), teinte, ÉTOFFE, 6, 3)
                self.m.boule(q + 0.017 * Y, (0.027, 0.023, 0.027), "cc6637", PATE)

    def sechoir(self, largeur, y=2.06, ble=False):
        self.bois((0, y, 0), (largeur, 0.092, 0.139), CHENE, BOIS, 0)
        for i in range(int(largeur / 0.388)):
            x = largeur * ((i + 0.5) / int(largeur / 0.388) - 0.5)
            p = self.p(x, y, 0.131)
            self.m.fut(p - self.v * 0.114, p, 0.024, 0.038, OR, LAITON)
            longueur = self.r.uniform(0.242, 0.399)
            ton = self.r.choice(("657f39", "538148", "a88656", "919a44"))
            for k in range(9):
                r = self.r.uniform(-0.13, 0.13)
                q = (
                    p
                    + self.u * r
                    - Y * (longueur + self.r.uniform(-0.039, 0.109))
                    + self.v * self.r.uniform(-0.053, 0.066)
                )
                self.m.fut(p, q, 0.011, 0.006, MIEL if ble else ton, GRAVURE, 6)
                if ble:
                    self.m.fut(q, q + (q - p) * 0.33, 0.025, 0.009, self.r.choice(FANES), CHAUME, 7)
                else:
                    for s in (-1, 1):
                        self.feuille(q, 0.053 * s * self.u + 0.062 * self.v - 0.152 * Y, 0.043, ton)
            self.m.fut(p - 0.085 * Y, p - 0.051 * Y, 0.059, 0.054, ROUGE if ble else CLAIR, GRAVURE)

    def chemin(self, w, d, ton):
        tisser(self, w, d, ton, passage=True)

    def tarte(self, x, h, z, r):
        p = self.p(x, h, z)
        self.m.fut(p, p + 0.025 * Y, r * 1.066, r * 1.122, "bacdba", ÉMAIL, 26)
        self.m.fut(p + 0.025 * Y, p + 0.089 * Y, 0.91 * r, r, "cf803b", PATE, 26)
        self.m.fut(p + 0.09 * Y, p + 0.105 * Y, r * 0.891, r * 0.88, "a43925", FRUIT, 26)
        for i in range(-3, 4):
            t = i * r * 0.233
            a = ((r * 0.91) ** 2 - t * t) ** 0.5
            self.bois((x + t, h + 0.108, z), (0.031, 0.024, a * 2), "ffbc5f", PATE, 2, 0.009)
            self.bois((x, h + 0.116, z + t), (a * 2, 0.021, 0.029), "ed9848", PATE, 0, 0.009)
        for i in range(24):
            self.m.boule(
                p + 0.088 * Y + r * 0.95 * (self.u * cos(i * tau / 24) + self.v * sin(i * tau / 24)),
                (0.029, 0.033, 0.031),
                "eda44c",
                PATE,
            )

    def gueridon(self, n, ton, dessert=False):
        h = 0.789
        r = 0.787 if n > 2 else 0.699
        self.appui((0, 0.395, 0), (r * 1.687, h, r * 1.687))
        self.tour(
            (0, 0, 0),
            [
                (0, 0.335),
                (0.054, 0.357),
                (0.112, 0.301),
                (0.164, 0.16),
                (0.256, 0.184),
                (0.424, 0.103),
                (0.563, 0.111),
                (0.626, 0.215),
                (0.703, 0.33),
            ],
            CHENE,
            BOIS,
            24,
        )
        for y, rayon in ((0.135, 0.24), (0.398, 0.119), (0.574, 0.147)):
            self.m.fut(self.p(0, y - 0.012, 0), self.p(0, y + 0.016, 0), rayon, rayon, OR, LAITON, 24)
        self.tour(
            (0, 0, 0),
            [(h - 0.102, r - 0.086), (h - 0.062, r - 0.065), (h - 0.054, r), (h - 0.011, r), (h, r - 0.012)],
            MIEL,
            BOIS,
            40,
        )
        self.m.fut(self.p(0, h, 0), self.p(0, h + 0.009, 0), r - 0.061, r - 0.06, ton, TOILE, 40)
        self.m.fut(self.p(0, h + 0.009, 0), self.p(0, h + 0.012, 0), r - 0.092, r - 0.09, LIN, ÉTOFFE, 40)
        for i in range(n):
            angle = tau * i / n
            u, v = cos(angle) * self.u + sin(angle) * self.v, cos(angle) * self.v - sin(angle) * self.u
            q = self.o + (r + 0.251 + self.r.uniform(-0.041, 0.055)) * v
            Artisan(self.l, q.x, q.z, self.h > 0.5, self.angle + angle + 0.11 * sin(i * 7.7)).siege(
                0, 0, 0.481, ton
            )
            p = self.o + Y * (h + 0.012) + v * (r - 0.288)
            self.m.fut(p, p + 0.022 * Y, 0.094, 0.141, ton, ÉMAIL, 24)
            self.m.fut(p + 0.022 * Y, p + 0.026 * Y, 0.129, 0.117, "f1e7bc", ÉMAIL, 24)
            for s in (-1, 1):
                a = p + u * 0.181 * s
                self.m.fut(a - 0.103 * v + 0.013 * Y, a + 0.12 * v + 0.008 * Y, 0.009, 0.012, ACIER, FER, 6)
                if s < 0:
                    self.m.boule(a - 0.094 * v + 0.012 * Y, (0.027, 0.009, 0.027), ACIER, FER, 8)
            self.pot(
                (r - 0.396) * -sin(angle) + 0.269 * cos(angle),
                h + 0.012,
                (r - 0.396) * cos(angle) + 0.269 * sin(angle),
                0.164,
                ton,
                "gobelet",
            )
        if dessert:
            self.tarte(0, h + 0.012, 0, 0.182)
        else:
            self.poterie(0, h + 0.012, 0, 0.294, ton, 1)
            for i in range(5):
                p = self.p(0, h + 0.285, 0)
                q = self.p(0.133 * sin(i * 2.39), h + self.r.uniform(0.44, 0.55), 0.139 * cos(i * 2.39))
                self.m.fut(p, q, 0.005, 0.004, VERT, FRUIT, 5)
                self.feuille((p + q) / 2, q - p - Y * 0.1, 0.024)
                self.m.boule(q, (0.041, 0.061, 0.041), "f59361" if i % 2 else "ffd94e", ÉTOFFE, 8, 4)

    def batterie(self, w):
        self.bois((0, 2.04, 0), (w, 0.109, 0.131), NOYER, GRAVURE, 0)
        for i in range(5):
            x = (i - 2) * w * 0.193
            r = (0.134, 0.192, 0.117, 0.209, 0.154)[i]
            q = self.p(x, 2.04, 0.102)
            self.m.fut(q - 0.083 * self.v, q + 0.075 * self.v, 0.014, 0.025, OR, LAITON, 8)
            d = q - Y * (r + 0.18)
            self.m.fut(d, q, 0.023, 0.02, NOYER, BOIS)
            self.m.fut(d, d + self.v * 0.083, r, r * 0.936, "c7703a", CUIVRE, 24)
            self.m.fut(d + 0.082 * self.v, d + 0.089 * self.v, r * 0.837, r * 0.741, "863726", CUIVRE, 24)
            self.m.fut(d + 0.09 * self.v, d + 0.11 * self.v, r * 0.271, r * 0.213, OR, LAITON, 16)

    def pain(self, x, y, z, baguette=False):
        r = 0.098 if baguette else 0.162
        w = 0.351 if baguette else 0.194
        # Section ovale et grignes ouvertes sur la croûte.
        p = self.p(x, y + r * 0.48, z)
        n = 16

        def bord(a, b):
            return p + self.u * w * sin(a) + (0.64 * Y * cos(b) + self.v * sin(b)) * r * cos(a)

        for i in range(10):
            a, c = [pi * (k / 10 - 0.5) for k in (i, i + 1)]
            for j in range(n):
                b, d = [tau * k / n for k in (j, j + 1)]
                pts = [bord(a, b), bord(a, d), bord(c, d), bord(c, b)]
                if i == 0:
                    pts.pop(0)
                if i == 9:
                    pts.pop(2)
                self.m.face(pts, ("d89645" if i % 2 else "d08335") if cos(b) > 0.066 else "f3bc61", PATE)
        for i in range(-2, 3) if baguette else range(-1, 2):
            a = i * 0.303
            self.m.courbe(
                [bord(a + t * 0.055 / w, t) + Y * 0.002 for t in (-0.622, -0.314, 0, 0.314, 0.622)],
                [0.005, 0.018, 0.021, 0.018, 0.005],
                "ffce77",
                PATE,
                7,
            )

    def four(self):
        h = self.l.etage - self.h
        self.appui((0, h / 2, 0), (2.315, h, 1.899))
        self.bois((0, 0.361, 0), (2.282, 0.722, 1.749), "a96b56", BLOC, 0, 0.072)
        self.bois((0, 0.763, 0), (2.428, 0.127, 2.009), "ead1a0", GRÈS, 0, 0.039)
        self.bois((0, 1.352, -0.143), (2.143, 1.091, 1.416), "ab6a51", BLOC, 0, 0.13)
        self.bois((0, 1.167, 0.569), (1.552, 0.709, 0.072), "2f1921", TERRE)
        for s in (-1, 1):
            self.bois((s * 0.919, 1.311, 0.655), (0.32, 1.032, 0.246), "a46048", BLOC)
            self.bois((s * 0.526, 1.011, 0.651), (0.238, 0.379, 0.261), "e7b577", GRÈS, 0, 0.016)
        # Voussoirs radiaux et clé saillante au-dessus de la gueule.
        for i in range(13):
            a = pi * (i + 0.5) / 13
            u = cos(a) * self.u + sin(a) * Y
            axes = (u, cos(a) * Y - sin(a) * self.u, self.v)
            q = self.p(0, 1.197, 0.637) + u * 0.529
            self.m.taille_douce(
                q,
                (0.324 if i == 6 else 0.259, 0.129, 0.357 if i == 6 else 0.289),
                "f1cd93" if i in (0, 6, 12) else "d79768",
                GRÈS,
                axes,
                k=2,
                coupe=0.019,
            )
        self.bois((0, 1.912, 0), (2.243, 0.152, 1.67), NOYER, GRAVURE, 0)
        self.bois((0, (1.981 + h) / 2, 0), (1.071, h - 1.981, 1.02), "dec198", BLOC)
        self.conduit()
        for i in range(9):
            self.m.boule(
                self.p(self.r.uniform(-0.314, 0.314), 0.863, self.r.uniform(0.66, 0.729)),
                (0.106, 0.061, 0.122),
                "ff6624",
                FEU,
            )
        self.l.atre = [round(v, 5) for v in self.p(0, 0.841, 0.645)]
        self.l.lumiere(self.p(0, 1.164, 1.354), "ff953d", 3.42, 0.78)
        self.tarte(0.814, 0.828, 0.785, 0.161)
        self.m.fut(self.p(0.778, 0.041, 1.158), self.p(1.019, 1.797, 0.802), 0.032, 0.027, CHENE, GRAVURE, 9)
        self.bois((0.824, 0.296, 1.131), (0.362, 0.49, 0.055), MIEL, BOIS, 2, 0.086)
        self.appui((0.811, 0.606, 0.976), (0.389, 1.212, 0.393))

    def farinier(self, x, z, haut=0.819):
        self.appui((x, haut * 0.5, z), (0.686, haut, 0.676))
        self.tour(
            (x, 0, z),
            [
                (0, 0.27),
                (0.089, 0.342),
                (haut * 0.563, 0.364),
                (haut * 0.81, 0.266),
                (haut * 0.94, 0.318),
                (haut, 0.331),
                (haut, 0.276),
                (haut * 0.918, 0.261),
            ],
            "d5b684",
            ÉTOFFE,
            20,
        )
        p = self.p(x, haut * 0.92, z)
        self.m.boule(p, (0.268, 0.079, 0.268), "fff1c8", PATE, 16, 6)
        self.m.fut(p + 0.02 * Y, p + 0.225 * Y + self.u * 0.115, 0.023, 0.022, CHENE, BOIS)
        for h in (0.287, 0.328):
            self.m.fut(
                self.p(x, haut * h, z),
                self.p(x, haut * (h + 0.023), z),
                0.359,
                0.361,
                ROUGE,
                ÉTOFFE,
                20,
                False,
            )

    def lame(self, x, h, z, taille, ton):
        # Arête centrale, ricasso et garde incurvée. Présentation sur patères.
        p = self.p(x, h, z)

        def point(u, y, v=0):
            return p + taille * (self.u * u + Y * y + self.v * v)

        for s in (-1, 1):
            t = "8da6b6" if s < 0 else "e5f1ed"
            a = point(0, 0.141, 0.024)
            q = point(0, 1.127, 0.024)
            b = point(s * 0.044, 0.176)
            c = point(s * 0.065, 1.111)
            for face in [[p, b, a], [a, b, c, q], [q, c, point(s * 0.061, 1.184), point(0, 1.184, 0.026)]]:
                self.m.face(face if s > 0 else list(reversed(face)), t, FER)
            self.m.courbe(
                [point(s * u, y) for u, y in ((0, 1.182), (0.137, 1.177), (0.23, 1.123))],
                [0.051 * taille, 0.03 * taille, 0.023 * taille],
                OR,
                LAITON,
                9,
            )
            self.m.boule(point(s * 0.23, 1.123), (0.032 * taille,) * 3, OR, LAITON)
        self.m.fut(point(0, 1.172), point(0, 1.496), 0.038 * taille, 0.03 * taille, ton, GRAVURE, 9)
        for i in range(5):
            y = 1.233 + 0.051 * i
            self.m.fut(point(0, y), point(0, y + 0.016), 0.038 * taille, 0.038 * taille, MIEL, LAITON, 8)
        self.m.boule(point(0, 1.489), (0.066 * taille,) * 3, OR, LAITON, 10, 6)
        self.m.boule(point(0, 1.18, 0.042), (0.061 * taille,) * 3, ton, ÉMAIL, 12, 6)
        for i in (-1, 1):
            self.m.fut(
                point(0.089 * i, 1.093, -0.206), point(0.089 * i, 1.093, 0.071), 0.025, 0.023, NOYER, GRAVURE
            )

    def ecu(self, x, h, z, ton, r):
        q = self.p(x, h, z)

        def rond(rayon, relief):
            return [
                q + (self.u * cos(i * tau / 32) + Y * sin(i * tau / 32)) * r * rayon + self.v * r * relief
                for i in range(32)
            ]

        self.m.fut(q - self.v * 0.087, q, r, r, NOYER, BOIS, 32)
        for a, b, y, t, c, m in [
            (1, 0.914, 0, 0.052, MIEL, LAITON),
            (0.914, 0.22, 0.052, 0.203, ton, BOIS),
            (0.22, 0.164, 0.203, 0.22, OR, LAITON),
        ]:
            v, w = rond(a, y), rond(b, t)
            for i in range(32):
                self.m.face([v[i - 1], v[i], w[i], w[i - 1]], c, m)
        self.m.boule(q + self.v * r * 0.196, (r * 0.187,) * 3, ACIER, FER, 16, 8)
        # Le motif épouse le bombé. Etoile, chevrons ou trèfle à trois feuilles.
        n = {ROUGE: 8, INDIGO: 4, VERT: 3, "873827": 6}.get(ton, 5)
        for i in range(n):
            angle = (i + 0.25 * (n % 2)) * tau / n
            u = self.u * cos(angle) + Y * sin(angle)
            v = Y * cos(angle) - self.u * sin(angle)

            def email(t, b=0):
                return q + r * (u * t + v * b + self.v * (0.26 - 0.218 * (t * t + b * b) ** 0.5))

            if n == 3:
                for s in (-1, 1):
                    self.m.face(
                        [
                            email(0.24),
                            email(0.504, 0.257 * s),
                            email(0.747, 0.143 * s),
                            email(0.826),
                            email(0.502),
                        ],
                        "dac575",
                        ÉMAIL,
                    )
            elif n == 4:
                for s in (-1, 1):
                    self.m.face(
                        [email(0.304, 0.303 * s), email(0.747), email(0.509), email(0.268, 0.204 * s)],
                        CLAIR,
                        ÉMAIL,
                    )
                    self.m.face(
                        [email(0.552, 0.344 * s), email(0.837), email(0.724), email(0.493, 0.28 * s)],
                        OR,
                        ÉMAIL,
                    )
            else:
                self.m.face(
                    [email(0.302, -0.09), email(0.777 if i % 2 else 0.889), email(0.302, 0.09)], CLAIR, ÉMAIL
                )
        for p in rond(0.96, 0.042)[::2]:
            self.m.boule(p, (0.022,) * 3, OR, LAITON, 7, 3)

    def ratelier(self, tons, blasons=False):
        w = len(tons) * (1.215 if blasons else 0.638) + 0.216
        h = 2.282
        self.appui((0, h / 2, 0), (w, h, 0.826))
        for s in (-1, 1):
            x = s * (w / 2 - 0.078)
            self.bois((x, h / 2, -0.18), (0.131, h, 0.208), CHENE, BOIS, 1)
            self.bois((x, 0.093, 0), (0.188, 0.186, 0.886), NOYER, BOIS, 2)
            self.m.poutre(self.p(x, 0.137, 0.371), self.p(x, 0.691, -0.172), 0.089, MIEL, GRAVURE)
            self.m.boule(self.p(x, h + 0.013, -0.181), (0.111,) * 3, OR, LAITON, 10, 5)
        self.bois((0, 1.25, -0.176), (w - 0.197, 1.769, 0.109), NOYER, BOIS)
        for y in (0.378, 2.127):
            self.bois((0, y, -0.106), (w + 0.087, 0.118, 0.254), MIEL, GRAVURE, 0)
            self.bois((0, y + 0.037, 0.026), (w + 0.066, 0.018, 0.02), OR, LAITON)
        for i, ton in enumerate(tons):
            pas = (w - 0.216) / len(tons)
            x = pas * (i - (len(tons) - 1) / 2)
            self.bois(
                (x, 1.244, -0.103), (pas - 0.047, 1.633, 0.042), "273849" if i % 2 == 0 else "422e37", ÉTOFFE
            )
            if blasons:
                self.ecu(x, 1.28, 0.031, ton, 0.547)
            else:
                t = [1.007, 0.875, 1.056, 0.753, 0.976][i % 5]
                self.lame(x, 1.521 - t * 1.093, 0.104, t, ton)

    def enclume(self):
        self.appui((0, 0.508, 0), (1.013, 1.017, 0.699))
        self.tour(
            (0, 0, 0),
            [(0, 0.4), (0.094, 0.388), (0.232, 0.334), (0.55, 0.302), (0.58, 0.309)],
            CHENE,
            BOIS,
            12,
        )
        for h, r in ((0.062, 0.409), (0.49, 0.327)):
            self.m.fut(self.p(0, h, 0), self.p(0, h + 0.062, 0), r, r - 0.009, NOIR, FER, 12)
        for y, w, d in (
            (0.637, 0.583, 0.421),
            (0.75, 0.374, 0.313),
            (0.864, 0.485, 0.32),
            (0.964, 0.787, 0.378),
        ):
            self.bois((0, y, 0), (w, 0.122, d), "6b686a" if y < 0.93 else "a4a8aa", FER, 0, 0.035)
        self.m.fut(self.p(-0.378, 0.931, 0), self.p(-0.803, 0.99, 0), 0.132, 0.014, "828a92", FER, 17)
        self.bois((0.547, 0.972, 0), (0.328, 0.123, 0.193), "777a85", FER, 0, 0.024)
        self.bois((-0.211, 1.092, 0.047), (0.136, 0.134, 0.309), NOIR, FER, 2, 0.024)
        self.m.fut(self.p(-0.306, 1.094, 0.047), self.p(0.285, 1.066, 0.099), 0.035, 0.04, MIEL, BOIS, 9)

    def casque(self, x, y, z, ton):
        self.tour(
            (x, y, z),
            [(0, 0.178), (0.037, 0.184), (0.158, 0.168), (0.23, 0.135), (0.304, 0.055), (0.311, 0.018)],
            ton,
            FER,
        )
        p = self.p(x, y, z)
        self.m.fut(p + 0.047 * Y, p + 0.073 * Y, 0.187, 0.184, OR, LAITON, 24)
        self.bois((x, y + 0.071, z + 0.172), (0.042, 0.143, 0.031), OR, LAITON, 1, 0.008)
        for s in (-1, 1):
            self.m.courbe(
                [p + s * self.u * 0.179 + Y * 0.037, p + s * self.u * 0.131 + Y * 0.255, p + Y * 0.317],
                0.013,
                OR,
                LAITON,
                7,
            )

    def pressoir(self):
        # Cage à claire-voie, vis en bois et gouttière au-dessus du baquet.
        self.appui((0, 1.353, 0), (2.036, 2.706, 1.614))
        for s in (-1, 1):
            self.bois((s * 0.919, 1.372, 0), (0.2, 2.741, 0.249), CHENE, BOIS, 1)
            self.bois((s * 0.919, 0.139, 0), (0.347, 0.278, 1.929), NOYER, BOIS, 2)
            for t in (-1, 1):
                self.m.poutre(
                    self.p(s * 0.919, 0.229, 0.849 * t), self.p(s * 0.919, 1.027, 0), 0.118, MIEL, BOIS
                )
            for y in (0.385, 2.37, 2.676):
                self.bois((s * 0.921, y, 0), (0.241, 0.081, 0.271), NOIR, FER)
        self.bois((0, 2.504, 0), (2.341, 0.251, 0.337), NOYER, GRAVURE, 0)
        self.bois((0, 0.486, 0), (2.16, 0.172, 1.473), CHENE, GRAVURE, 0)
        self.tour((0, 0.57, 0), [(0, 0.741), (0.081, 0.767), (0.131, 0.679)], NOYER, BOIS, 28)
        a = self.p(0, 0.694, 0)
        self.m.fut(a, a + Y * 0.746, 0.568, 0.571, "8e3721", FRUIT, 24)
        for j in range(24):
            t = j * tau / 24
            p = a + 0.61 * (self.u * cos(t) + self.v * sin(t))
            self.m.taille_douce(
                p + 0.411 * Y,
                (0.138, 0.823, 0.077),
                MIEL if j % 3 else CHENE,
                BOIS,
                (self.u * sin(t) - self.v * cos(t), Y, self.u * cos(t) + self.v * sin(t)),
                k=1,
                coupe=0.012,
            )
        for y in (0.797, 1.361):
            p = self.p(0, y, 0)
            self.m.fut(p, p + Y * 0.093, 0.663, 0.663, NOIR, FER, 28, False)
            for i in range(12):
                self.m.boule(
                    p + Y * 0.048 + 0.664 * (self.u * cos(tau * i / 12) + self.v * sin(tau * i / 12)),
                    (0.024,) * 3,
                    OR,
                    LAITON,
                )
        self.tour((0, 1.518, 0), [(0, 0.595), (0.066, 0.599), (0.166, 0.418), (0.211, 0.206)], MIEL, BOIS, 24)
        self.m.fut(self.p(0, 1.703, 0), self.p(0, 3.073, 0), 0.129, 0.129, NOYER, BOIS, 14)
        vis = [self.p(0.133 * cos(i * 0.491), 1.746 + 0.006 * i, 0.133 * sin(i * 0.491)) for i in range(212)]
        self.m.courbe(vis, 0.022, "bf8354", GRAVURE, 6)
        self.m.fut(self.p(0, 1.875, 0), self.p(0, 2.174, 0), 0.207, 0.207, CHENE, GRAVURE, 8)
        for s in (-1, 1):
            q = self.p(s * 1.221, 2.024, -s * 0.489)
            self.m.fut(self.p(0, 2.024, 0), q, 0.055, 0.048, MIEL, BOIS, 10)
            self.m.boule(q, (0.081,) * 3, NOIR, FER, 9, 5)
        for s in (-1, 1):
            self.m.poutre(
                self.p(0.069 * s, 0.659, 0.702), self.p(0.069 * s, 0.471, 1.148), 0.093, CHENE, BOIS, 0.062
            )
        self.m.poutre(self.p(0, 0.617, 0.695), self.p(0, 0.428, 1.148), 0.038, NOYER, BOIS, 0.147)
        self.appui((0, 0.209, 1.135), (0.623, 0.418, 0.65))
        self.tour((0, 0, 1.141), [(0, 0.242), (0.368, 0.327), (0.368, 0.285), (0.158, 0.236)], CHENE, BOIS, 16)
        p = self.p(0, 0.163, 1.141)
        self.m.fut(p, p + 0.013 * Y, 0.234, 0.241, "d39433", ÉMAIL, 24)
        for h in (0.06, 0.278):
            p = self.p(0, h, 1.141)
            self.m.fut(p, p + Y * 0.039, 0.262 + h * 0.217, 0.271 + h * 0.217, NOIR, FER, 16, False)

    def lit_a_rideaux(self, ton, w):
        self.lit(ton, w)
        h = min(self.l.e - self.h - 0.416, 2.326)
        for t in (-1, 1):
            self.bois((0, h, t * 1.025), (w + 0.164, 0.136, 0.101), NOYER, GRAVURE, 0)
            for s in (-1, 1):
                p = self.p(s * w / 2, 0, t * 1.025)
                self.m.fut(p + Y * 0.643, p + Y * h, 0.053, 0.044, CHENE, GRAVURE, 12)
                for y in (1.071, h - 0.089, h + 0.106):
                    self.m.fut(p + Y * (y - 0.025), p + Y * (y + 0.027), 0.072, 0.078, MIEL, LAITON, 10)

            # Feston incurvé souligné d'un passepoil.
            def ourlet(i):
                x = i / 30 - 0.5
                return self.p(
                    (w + 0.143) * x, h - 0.099 - 0.168 * cos(pi * x), t * (1.093 + 0.017 * cos(39 * x))
                )

            for i in range(30):
                p, q = ourlet(i), ourlet(i + 1)
                a, b = (p + Y * (self.h + h + 0.041 - p.y), q + Y * (self.h + h + 0.041 - q.y))
                self.m.face(
                    [p, q, b, a] if t > 0 else [q, p, a, b], melange(ton, 1.0 + 0.129 * cos(1.34 * i)), ÉTOFFE
                )
                self.m.poutre(p, q, 0.021, CLAIR, ÉTOFFE)
        for s in (-1, 1):
            self.bois((s * w / 2, h, 0), (0.096, 0.117, 2.137), NOYER, GRAVURE, 2)
            for i in range(10):
                a = self.p(s * (w / 2 + 0.065 + 0.037 * (i % 2)), h - 0.031, 1.016 - 0.073 * i)
                b = self.p(s * (w / 2 + 0.086 + 0.018 * (i % 2)), 1.214, 1.031 - 0.023 * i)
                c = self.p(s * (w / 2 + 0.082 + 0.025 * (i % 2)), 0.357, 1.032 - 0.05 * i)
                self.m.poutre(a, b, 0.055, ton, ÉTOFFE, 0.088)
                self.m.poutre(b, c, 0.047, ton, ÉTOFFE, 0.065)
            self.bois((s * (w / 2 + 0.082), 1.214, 0.933), (0.116, 0.059, 0.289), CLAIR, ÉTOFFE, 2)

    def tambour(self, x, h, z, rayon, ton):
        # Broderie tendue entre deux cercles de hêtre. Les points composent
        # une marguerite et deux épis sur l'étoffe écrue.
        p = self.p(x, h, z)
        self.m.fut(p - self.v * 0.041, p + self.v * 0.021, rayon, rayon, MIEL, GRAVURE, 32)
        self.m.fut(p + self.v * 0.021, p + self.v * 0.029, rayon - 0.032, rayon - 0.032, LIN, ÉTOFFE, 32)
        self.bois((x, h + rayon + 0.023, z), (0.101, 0.071, 0.061), OR, LAITON, 0, 0.009)
        p += self.v * 0.034
        for i in range(8):
            a = i * tau / 8
            u = self.u * cos(a) + Y * sin(a)
            v = self.u * sin(a) - Y * cos(a)

            def point(r, t):
                return p + (r * u + t * v) * rayon

            for s in (-1, 1):
                self.m.face(
                    [point(0.109, 0), point(0.372, s * 0.123), point(0.622, 0)],
                    ton if s < 0 else melange(ton, 1.35),
                    ÉTOFFE,
                )
            self.m.poutre(point(0.691, 0), point(0.758, 0.146), 0.016, VERT, ÉTOFFE)
            self.m.poutre(point(0.691, 0), point(0.758, -0.146), 0.016, VERT, ÉTOFFE)
        self.m.fut(p, p + self.v * 0.012, rayon * 0.161, rayon * 0.149, MIEL, ÉTOFFE, 14)

    def petit_meuble(self, ton):
        # Table de chevet, tiroir en doucine et lampe à huile.
        self.table(0.747, 0.719, 0.671)
        self.bois((0, 0.531, 0), (0.607, 0.185, 0.584), NOYER, BOIS, 0)
        self.bois((0, 0.517, -0.316), (0.572, 0.159, 0.059), CHENE, GRAVURE, 0)
        self.m.boule(self.p(0, 0.52, -0.367), (0.047, 0.048, 0.045), OR, LAITON)
        self.poterie(-0.149, 0.672, 0.043, 0.194, ton, 2)
        self.bougie(0.179, 0.672, 0.107, 0.232)
        self.bois((0.136, 0.688, -0.139), (0.201, 0.027, 0.206), ton, GRAVURE, 0, 0.006)
        self.l.lumiere(self.p(0.179, 1.204, 0.107), "ffd493", 1.877, 0.238)

    def claustra(self, w, h, ton):
        # Paravent ajouré à lames et panneaux tissés, tenu par deux semelles.
        self.appui((0, h / 2, 0), (w, h, 0.204))
        for s in (-1, 1):
            self.bois((s * w / 2, h / 2, 0), (0.113, h, 0.106), NOYER, GRAVURE, 1)
            self.bois((s * w / 2, 0.081, 0), (0.179, 0.163, 0.597), MIEL, BOIS, 2)
            self.appui((s * w / 2, 0.106, 0), (0.179, 0.212, 0.593))
            self.m.boule(self.p(s * w / 2, h + 0.033, 0), (0.079,) * 3, OR, LAITON)
        for y in (0.212, 1.048, h - 0.086):
            self.bois((0, y, 0), (w, 0.118, 0.123), CHENE, BOIS, 0)
        self.bois((0, 0.627, 0), (w - 0.057, 0.793, 0.048), ton, ÉTOFFE)
        n = round(w / 0.294)
        for i in range(n):
            x = w * ((i + 0.5) / n - 0.5)
            self.bois((x, (h + 0.971) / 2, 0), (0.058, h - 1.026, 0.061), MIEL, BOIS, 1)
            for s in (-1, 1):
                self.bois((x, 0.627, 0.038 * s), (0.023, 0.732, 0.019), NOYER, GRAVURE, 1)
                self.m.boule(self.p(x, 0.62, 0.053 * s), (0.055, 0.058, 0.031), OR, LAITON, 8, 4)
        for i in range(n - 1):
            x = w * ((i + 1) / n - 0.5)
            for s in (-1, 1):
                a = self.p(x - w / n * 0.5, (h + 1) / 2, 0)
                c = self.p(x + w / n * 0.5, (h + 1) / 2, 0)
                b = self.p(x, (h + 1) / 2 + s * 0.226, 0)
                self.m.poutre(a, b, 0.033, CHENE, GRAVURE)
                self.m.poutre(b, c, 0.033, CHENE, GRAVURE)

    def planches(self, w):
        # Trois spécimens du jardin sur papier pelure, au-dessus de l'herbier.
        self.bois((0, 2.049, 0), (w, 0.081, 0.112), CHENE, GRAVURE, 0)
        for i in range(3):
            x = (i - 1) * w * 0.319
            self.bois((x, 1.639, 0.017), (0.469, 0.665, 0.039), NOYER, GRAVURE, 2, 0.014)
            self.bois((x, 1.639, 0.046), (0.421, 0.611, 0.032), "efd4a4", ÉTOFFE)
            self.m.fut(self.p(x, 1.43, 0.067), self.p(x + 0.044, 1.802, 0.067), 0.006, 0.004, "5a5d42", GRAVURE)
            for j in range(7):
                s = 1 if j % 2 == 0 else -1
                q = self.p(x + 0.006 * j, 1.461 + j * 0.048, 0.072)
                self.feuille(q, 0.122 * s * self.u + 0.069 * Y, 0.039, FEUILLE[(i + j) % 5])
            q = self.p(x + 0.039, 1.816, 0.072)
            for j in range(5):
                p = q + (0.041 * cos(j * tau / 5) * self.u + 0.041 * sin(j * tau / 5) * Y)
                self.m.boule(p, (0.032, 0.03, 0.008), (ROUGE, "ffb43d", INDIGO)[i], ÉTOFFE, 7, 3)
            self.m.boule(q + 0.009 * self.v, (0.026, 0.026, 0.014), MIEL, ÉTOFFE)
            self.bois((x, 1.389, 0.069), (0.159, 0.019, 0.009), NOYER, GRAVURE)

    def rateau(self, x, h, z, incline):
        u = self.u * cos(incline) + Y * sin(incline)
        a = Y * cos(incline) - self.u * sin(incline)
        p = self.p(x, h, z)
        self.m.fut(p, p + a * 1.852, 0.028, 0.021, MIEL, BOIS, 9)
        self.m.poutre(p - 0.366 * u, p + 0.366 * u, 0.072, CHENE, GRAVURE)
        for i in range(-4, 5):
            q = p + u * i * 0.081
            self.m.fut(q, q + 0.17 * self.v, 0.017, 0.011, NOYER, BOIS, 6)

    def moulin(self, x, z):
        self.appui((x, 0.453, z), (1.344, 0.906, 1.226))
        p = self.p(x, 0, z)
        for a, b, r, c, mat in [
            (0, 0.161, 0.617, NOYER, BOIS),
            (0.161, 0.572, 0.531, CHENE, BOIS),
            (0.571, 0.697, 0.614, "ae9885", GRÈS),
            (0.697, 0.891, 0.574, "dacbb3", GRÈS),
        ]:
            self.m.fut(p + Y * a, p + Y * b, r, r, c, mat, 36)
        for i in range(24):
            u = self.u * cos(tau * i / 24) + self.v * sin(tau * i / 24)
            v = u.cross(Y)
            self.m.poutre(
                p + Y * 0.895 + u * 0.14, p + Y * 0.895 + u * 0.52 + 0.132 * v, 0.006, "7e6451", TERRE, 0.017
            )
        self.m.fut(p + 0.889 * Y, p + 0.914 * Y, 0.143, 0.122, NOYER, GRAVURE, 24)
        self.m.fut(p + 0.913 * Y, p + 0.924 * Y, 0.059, 0.054, NOIR, TERRE, 16)
        p += self.u * 0.361 + self.v * 0.151
        self.m.fut(p + 0.887 * Y, p + Y * 1.188, 0.041, 0.039, MIEL, GRAVURE, 12)
        self.m.boule(p + 1.188 * Y, (0.062,) * 3, CHENE, BOIS, 12, 6)

    def tournette(self):
        self.appui((0, 0.441, 0), (1.185, 0.882, 1.14))
        self.tour(
            (0, 0, 0),
            [(0, 0.253), (0.086, 0.311), (0.16, 0.109), (0.754, 0.087), (0.813, 0.258)],
            NOYER,
            GRAVURE,
        )
        for y, r, t in ((0.203, 0.55, CHENE), (0.783, 0.423, "c79366"), (0.863, 0.358, "a49c85")):
            p = self.p(0, y, 0)
            self.m.fut(p, p + 0.064 * Y, r, r, t, BOIS if y < 0.85 else GRÈS, 32)
        self.poterie(0, 0.928, 0, 0.532, "c77f58", 0)
        for i in range(5):
            p = self.p(0, 1.122 + i * 0.021, 0)
            self.m.fut(p, p + 0.009 * Y, 0.209, 0.21, "b96b4a", TERRE, 24, False)

    def engobes(self):
        self.table(2.396, 0.936)
        for i, c in enumerate(("b73a29", "e99b40", "1f8179", "244975")):
            x = (i - 1.5) * 0.303
            self.poterie(x, 0.816, 0.224, 0.154, "e9cca1", 2)
            p = self.p(x, 0.943, 0.224)
            self.m.fut(p, p + 0.009 * Y, 0.098, 0.1, c, ÉMAIL, 16)
            q = p + Y * 0.151 + 0.193 * self.u
            self.m.fut(p, q, 0.009, 0.012, NOYER, BOIS, 6)
            self.m.fut(p, q * 0.19 + p * 0.81, 0.021, 0.018, c, ÉTOFFE, 6)
        for i in (-1, 1):
            self.poterie(i * 0.872, 0.816, -0.087, 0.472, "789f9b" if i > 0 else "c77f58", 0)
        for i in range(7):
            x = self.r.uniform(-0.478, 0.403)
            z = self.r.uniform(-0.35, -0.087)
            self.m.boule(self.p(x, 0.868, z), (0.089, 0.067, 0.097), "c88054", TERRE, 8, 4)

    def dressoir(self, w, hauts):
        self.appui((0, hauts * 0.291, 0), (w, hauts * 0.582, 0.661))
        for s in (-1, 1):
            for t in (-1, 1):
                self.bois(
                    (s * (w * 0.5 - 0.062), hauts * 0.291, t * 0.241),
                    (0.096, hauts * 0.582, 0.096),
                    NOYER,
                    BOIS,
                    1,
                )
        for j in range(hauts):
            y = 0.163 + j * 0.57
            self.bois((0, y - 0.042, 0), (w + 0.051, 0.082, 0.66), MIEL, BOIS, 0)
            n = int((w - 0.2) / 0.463)
            for i in range(n):
                x = (w - 0.338) * ((i + 0.5) / n - 0.5)
                t = self.r.choice((0, 1, 1, 2))
                self.poterie(
                    x,
                    y,
                    self.r.uniform(-0.083, 0.062),
                    self.r.uniform(0.299, 0.427) if t != 2 else 0.213,
                    self.r.choice(VERNIS) if j else "c77f58",
                    t,
                )

    def stalle(self, w):
        self.bois((0, 0.062, -0.228), (w, 0.111, 2.391), "e9bd6c", CHAUME, 1, 0.05)
        for j in range(110):
            p = self.p(self.r.uniform(-w * 0.479, w * 0.479), 0.123, self.r.uniform(-1.368, 0.937))
            a = self.r.uniform(0, tau)
            q = (
                p
                + (cos(a) * self.u + sin(a) * self.v) * self.r.uniform(0.116, 0.378)
                + Y * self.r.uniform(0.001, 0.036)
            )
            self.m.poutre(p, q, 0.009, self.r.choice(FANES), CHAUME, 0.023)
        for s in (-1, 1):
            for t in (-1, 1):
                z = t * 1.229 - 0.107
                x = s * (w / 2 - 0.039)
                self.bois((x, 0.839, z), (0.139, 1.678, 0.14), NOYER, BOIS, 1)
                self.bois((x, 1.643, z), (0.164, 0.093, 0.162), MIEL, GRAVURE, 1)
            for j in range(4):
                self.bois((x, 0.268 + j * 0.389, -0.117), (0.088, 0.169, 2.469), CHENE, BOIS, 2)
            self.appui((x, 0.813, -0.113), (0.14, 1.626, 2.584))
        for i in range(7):
            self.bois(
                (w / 2 - 1.304 + i * 0.187, 0.552, 1.115),
                (0.178, 1.005, 0.074),
                MIEL if i % 2 else CHENE,
                BOIS,
                1,
            )
        self.bois((w / 2 - 0.723, 1.097, 1.122), (1.387, 0.134, 0.137), NOYER, BOIS, 0)
        self.m.poutre(
            self.p(w / 2 - 1.32, 0.179, 1.175), self.p(w / 2 - 0.177, 1.021, 1.175), 0.102, NOYER, BOIS
        )
        self.appui((w / 2 - 0.728, 0.572, 1.111), (1.435, 1.144, 0.173))
        # Râtelier de foin incliné, séparé du passage entre les stalles.
        self.bois((0, 0.413, -1.048), (w - 0.233, 0.178, 0.654), CHENE, BOIS, 0)
        self.bois((0, 0.664, -1.083), (w - 0.273, 0.44, 0.521), "f3c06b", CHAUME, 0, 0.079)
        for i in range(9):
            x = (i - 4) * (w - 0.311) / 8
            self.m.poutre(self.p(x, 0.439, -0.814), self.p(x, 0.998, -0.577), 0.062, MIEL, BOIS)
        self.bois((0, 0.997, -0.589), (w - 0.152, 0.083, 0.086), NOYER, GRAVURE, 0)
        self.appui((0, 0.562, -0.961), (w - 0.156, 0.927, 0.777))


def restaurant(l):
    # Le passe-plat ouvre sur le service. Trois îlots libèrent la traversée nord-sud.
    Artisan(l, -5.64, -1.81).foyer()
    Artisan(l, -8.944, -1.191, angle=-pi / 2).bibliotheque(3.654, "vaisselle")
    Artisan(l, -7.327, -3.546).tonneau(1.23)
    cuisine = Artisan(l, -5.944, 0.791)
    cuisine.table(5.346, 1.003, 1.045, True)
    cuisine.tarte(-1.129, 1.046, 0.151, 0.239)
    cuisine.tarte(-1.731, 1.046, -0.108, 0.178)
    for i in range(3):
        cuisine.pain(0.522 + 0.444 * i, 1.046, 0.094 - 0.053 * i)
    cuisine.fleurs(2.153, 1.046, -0.073, VERT)
    cuisine.pot(-2.187, 1.046, 0.049, 0.428, INDIGO, "pichet")
    # Batterie suspendue entre la salle et le foyer.
    barre = Artisan(l, -6.727, 0.306)
    barre.batterie(2.947)
    for x in (-1.396, 1.396):
        barre.m.fut(barre.p(x, 2.043, 0), barre.p(x, l.etage - 0.485, 0), 0.017, 0.017, NOIR, FER, 6)
    for x, z, n, a, ton, tarte in (
        (-5.22, 3.012, 2, pi / 2, ROUGE, False),
        (3.886, 2.458, 3, 0.18, VERT, True),
        (7.692, 2.32, 4, 0.785, ROUGE, False),
        (6.613, -1.351, 4, 0.18, INDIGO, True),
    ):
        Artisan(l, x, z, angle=a).gueridon(n, ton, tarte)
    Artisan(l, 5.627, -4.066).bibliotheque(3.412, "vaisselle")
    Artisan(l, 8.225, -3.387).plante()
    Artisan(l, 0, 1.032).chemin(2.55, 5.52, l.ton)
    Artisan(l, 0.943, -l.b + 2.202).fresque(1.879, 0.898, 3)
    Artisan(l, 7.763, 1.084, True).repas(2.518)
    Artisan(l, 2.798, 3.425, True, pi / 2).claustra(1.983, 1.728, "396f57")
    Artisan(l, -2.798, 3.425, True, pi / 2).claustra(1.983, 1.728, "396f57")
    Artisan(l, 5.839, -3.776, True).bibliotheque(3.751, "linge")
    Artisan(l, 4.876, 1.956, True).gueridon(3, INDIGO, False)
    Artisan(l, 0, 2.463, True).chemin(4.391, 3.071, VERT)
    Artisan(l, -4.677, 2.113, True, -0.14).gueridon(4, ROUGE, True)
    Artisan(l, -8.106, 1.603, True, pi / 2).gueridon(2, VERT)
    Artisan(l, -8.919, -1.464, True, -pi / 2).bibliotheque(3.504, "vaisselle")
    Artisan(l, 9.58, -1.369, True, pi / 2).fresque(2.781, 1.08, 4)
    for s in (-1, 1):
        m = Artisan(l, s * 1.861, 3.564, True)
        m.table(1.273, 0.694, 0.764)
        m.fleurs(0, 0.764, 0, ROUGE if s < 0 else INDIGO)


def logement(l):
    # Une grande pièce à vivre. La petite collection de plantes suit les fenêtres du levant.
    Artisan(l, -5.267, -1.515).foyer()
    Artisan(l, -7.579, 1.188, angle=-pi / 2).bibliotheque(2.633, "vaisselle")
    Artisan(l, -4.564, 1.866, angle=-0.05).repas(2.32)
    Artisan(l, -1.632, 3.512).plante()
    Artisan(l, 0.93, -l.b + 2.199).fresque(1.665, 0.874, 1)
    Artisan(l, 6.905, -0.498, angle=pi / 2).ecritoire()
    Artisan(l, 5.773, -0.541, angle=pi / 2).siege(0, 0, 0.622, VERT)
    Artisan(l, 4.658, -3.689).bibliotheque(2.528, "livres")
    Artisan(l, 4.771, 0.963).chemin(3.8, 4.035, "7b774e")
    Artisan(l, 3.551, 1.028, angle=-1.42).siege(0, 0, 1.677, "b64c3c")
    Artisan(l, 4.79, 1.161).coffre(1.116)
    jardin = Artisan(l, 5.183, 3.42)
    jardin.table(4.072, 0.66, 0.688)
    for i in range(5):
        jardin.fleurs((i - 2) * 0.73, 0.688, 0.022, VERNIS[i], i % 2 == 1)
    Artisan(l, -5.223, 2.533, True).lit_a_rideaux("657845", 1.94)
    Artisan(l, -6.857, 3.027, True).petit_meuble(VERT)
    Artisan(l, -1.676, 2.497, True, -pi / 2).claustra(2.952, 2.082, "798544")
    Artisan(l, -5.232, 0.784, True).coffre(1.851)
    Artisan(l, -7.503, 0.201, True, -pi / 2).bibliotheque(3.626, "linge")
    Artisan(l, -3.172, 1.736, True).chemin(1.574, 3.457, l.ton)
    Artisan(l, 7.297, 0.73, True, pi / 2).dressoir(4.114, 3)
    Artisan(l, 4.677, -3.669, True).bibliotheque(2.474, "livres")
    Artisan(l, 3.548, 2.876, True, pi).ecritoire(herbier=True)
    Artisan(l, 3.56, 1.757, True, pi).siege(0, 0, 0.607, VERT)
    Artisan(l, 2.659, 0.385, True).tapis(3.973, 2.967, "4b826c")
    Artisan(l, 8.034, -2.36, True, pi / 2).sechoir(2.235, 2.153)
    Artisan(l, 1.665, 2.383, True, -pi / 2).claustra(2.95, 2.149, "547b63")
    Artisan(l, 1.744, 2.383, True, -pi / 2).planches(1.957)
    Artisan(l, 0.446, 3.284, True).fleurs(0, 0, 0, VERT, True)


def fournil(l):
    Artisan(l, -5.718, -1.743).four()
    Artisan(l, -8.857, 0.493, angle=-pi / 2).bibliotheque(3.841, "reserve")
    Artisan(l, -8.471, -2.973).farinier(0, 0)
    Artisan(l, -7.666, -3.352).farinier(0, 0, 1.019)
    poste = Artisan(l, -5.115, 1.556)
    poste.table(3.907, 1.243, 0.876)
    for i in range(4):
        if i % 2 == 0:
            poste.pain(-1.423 + i * 0.228, 0.876, 0.175)
        else:
            poste.pain(-0.411, 0.876, -0.169 + 0.235 * (i - 1), True)
    poste.cueillette(1.241, 0.876, -0.146)
    poste.poterie(0.621, 0.876, 0.285, 0.287, "c77f58", 2)
    Artisan(l, -4.693, 4.127, angle=pi).coffre(2.78)
    Artisan(l, -2.671, 3.832).farinier(0, 0)
    Artisan(l, 1.254, -l.b + 2.198).sechoir(1.526, 1.25, True)
    etal = Artisan(l, 4.99, 1.339, angle=-0.143)
    etal.table(4.797, 1.291, 0.991, True)
    for i in range(5):
        etal.pain(0.042, 0.991, -0.472 + i * 0.221, True)
        etal.pain(-1.864 + i * 0.313, 0.991, 0.33 - 0.187 * (i % 2))
    etal.tarte(0.976, 0.991, 0.133, 0.309)
    etal.tarte(1.726, 0.991, -0.136, 0.273)
    Artisan(l, 8.931, 0.369, angle=pi / 2).bibliotheque(3.66, "vaisselle")
    Artisan(l, 5.193, -3.777).repas(2.367)
    Artisan(l, 7.489, -3.516).tonneau(1.098)
    Artisan(l, 8.504, -3.789).tonneau(0.857)
    Artisan(l, 4.957, 3.821).chemin(4.625, 1.856, "925232")
    Artisan(l, -6.137, 3.467, True).lit("b78042", 1.717)
    Artisan(l, -7.684, 4.039, True).petit_meuble(ROUGE)
    Artisan(l, -2.64, 3.402, True, -pi / 2).claustra(2.764, 2.072, "ad5944")
    Artisan(l, -7.644, -0.147).moulin(0, 0)
    Artisan(l, -8.92, 1.979, True, -pi / 2).bibliotheque(3.529, "linge")
    Artisan(l, -4.162, 3.99, True).coffre(1.533)
    Artisan(l, -5.769, 1.094, True).chemin(4.617, 1.752, l.ton)
    Artisan(l, -9.593, -2.612, True, -pi / 2).sechoir(2.831, 2.037, True)
    Artisan(l, 3.561, 2.122, True).repas(2.552)
    Artisan(l, 8.813, 2.422, True, pi / 2).bibliotheque(3.555, "livres")
    Artisan(l, 5.56, -4.431, True).bibliotheque(3.216, "reserve")
    Artisan(l, 6.842, -1.651, True).farinier(0, 0)
    Artisan(l, 7.433, -2.561, True).farinier(0.24, 0, 0.955)
    Artisan(l, 9.575, -2.331, True, pi / 2).fresque(2.848, 1.067, 3)
    Artisan(l, 0.041, 3.227, True).plante()


def armurerie(l):
    Artisan(l, -0.366, -3.899).ratelier((INDIGO, VERT, ROUGE, INDIGO, "595675"))
    Artisan(l, 4.413, -3.798, angle=0.134).ratelier((ROUGE, INDIGO, VERT), True)
    Artisan(l, -4.885, -3.616, angle=-0.181).ratelier(("873827", "477580"), True)
    Artisan(l, -6.372, -0.007, angle=-pi / 2).ratelier((ROUGE, NOIR, VERT, ROUGE, NOIR))
    comptoir = Artisan(l, 3.519, 0.727, angle=-0.32)
    comptoir.table(3.836, 1.077, 0.984, True)
    for i, ton in enumerate(("96acb7", "67555d", "8e999b")):
        comptoir.casque(0.088 + i * 0.565, 0.984, 0.01, ton)
    comptoir.livre(-0.916, 0.984, 0.092, ROUGE, True)
    comptoir.bougie(-1.527, 0.984, -0.2)
    Artisan(l, -3.639, 0.064, angle=-0.329).enclume()
    Artisan(l, -4.536, 3.214, angle=pi).coffre(2.449)
    Artisan(l, 6.412, 0.52, angle=pi / 2).bibliotheque(3.379, "reserve")
    Artisan(l, 4.214, 3.327, angle=pi).ratelier((INDIGO, NOIR, "4e9e9a", NOIR))
    Artisan(l, -0.373, -0.179).chemin(2.728, 7.127, "304b67")
    Artisan(l, -4.181, -1.481).tapis(3.65, 2.139, "934d31")
    # Les deux appliques latérales laissent l'axe du soleil dégagé depuis le seuil.
    for x in (-4.414, 3.695):
        Artisan(l, x, -2.524).suspension(2.558, 3.757)


def botte_ouverte(m, p, a, rng):
    """Les extrémités coupées et mèches de rive rompent l'arête des ballots."""
    from random import Random

    bottes(m, p, a, rng)
    foin = Random(round(4513 * p.x + 82 * p.y - 337 * p.z))
    u, _, v = rotation(a)
    for s in (-1, 1):
        for i in range(72):
            q = p + u * s * 0.484 + v * foin.uniform(-0.241, 0.241) + Y * foin.uniform(0.048, 0.537)
            direction = (
                u * s * foin.uniform(0.06, 0.129)
                + v * foin.uniform(-0.069, 0.069)
                + Y * foin.uniform(-0.046, 0.073)
            )
            k = q + direction * 0.742
            brin = v * foin.uniform(0.003, 0.011) + Y * foin.uniform(-0.011, 0.011)
            ton = foin.choice(FANES)
            m.face([q - brin, q + brin, k + brin, k - brin], ton, CHAUME)
            m.face([k - brin, k + brin, q + direction - Y * foin.uniform(0.004, 0.038)], ton, CHAUME)
        for i in range(52):
            q = p + v * s * 0.203 + u * foin.uniform(-0.482, 0.452) + Y * 0.546
            k = q + u * foin.uniform(-0.118, 0.125) + Y * foin.uniform(0.023, 0.056) + v * s * 0.073
            brin = u * foin.uniform(0.004, 0.009)
            ton = foin.choice(FANES)
            m.face([q - brin, q + brin, k + brin, k - brin], ton, CHAUME)
            m.face(
                [k - brin, k + brin, k + v * s * foin.uniform(0.014, 0.079) - Y * foin.uniform(0.019, 0.129)],
                ton,
                CHAUME,
            )


def etable(l):
    # Le foin sec est le repère du texte. Les trois stalles restent vides.
    for x in (-7.664, -4.225, 4.062):
        Artisan(l, x, -2.424).stalle(3.285)
    for x in (-6.006, -2.556, 2.393, 5.748):
        p = Artisan(l, x, -1.274)
        p.bois((0, 1.655, 0), (0.163, 3.31, 0.161), NOYER, GRAVURE, 1)
        p.appui((0, 1.655, 0), (0.163, 3.31, 0.161))
        for s in (-1, 1):
            p.m.poutre(p.p(0, 2.216, 0), p.p(0.907 * s, 3.193, 0), 0.121, CHENE, BOIS)
    m = Artisan(l, 0, 0)
    m.bois((0, 3.174, -1.274), (2 * l.a - 0.45, 0.218, 0.193), MIEL, BOIS, 0)
    m.bois((0, 2.258, -3.834), (4.13, 0.205, 0.211), CHENE, BOIS, 0)
    for x in (-1.428, -0.449, 0.53, 1.509):
        harnais(m.m, m.p(x, 2.221, -3.746))
    for j in range(3):
        for i in range(4 - j):
            x = -8.337 + 1.089 * i + j * 0.51
            z = 2.877 + 0.047 * l.rng.random()
            botte_ouverte(m.m, m.p(x, j * 0.568, z), 0.053 * l.rng.uniform(-1, 1), l.rng)
    m.appui((-6.703, 0.834, 2.921), (4.272, 1.669, 0.642))
    for x, z in [(-7.627, 2.151), (-5.614, 2.167), (6.596, -2.877), (7.671, -2.943), (8.768, -2.864)]:
        botte_ouverte(m.m, m.p(x, 0, z), 0.065 * l.rng.uniform(-1, 1), l.rng)
        m.appui((x, 0.282, z), (1.044, 0.564, 0.573))
    for x, z in ((-3.312, 3.396), (5.122, 3.415)):
        roue(m.m, m.p(x, 0.831, z), m.v, m.u, 0.811, 0.136, l.rng)
        m.appui((x, 0.792, z), (1.661, 1.584, 0.387))
        m.bois((x, 1.124, z + 0.344), (1.912, 0.116, 0.135), NOYER, BOIS, 0)
    Artisan(l, 7.562, 1.447).tonneau(1.038)
    Artisan(l, 8.558, 1.839).tonneau(1.367)
    Artisan(l, 8.855, 0.466).tonneau(0.863)
    Artisan(l, 9.546, -1.231, angle=pi / 2).sechoir(3.364, 2.181, True)
    outils = Artisan(l, -9.438, 0.39, angle=-pi / 2)
    outils.bois((0, 1.574, -0.158), (2.317, 0.089, 0.215), CHENE, GRAVURE, 0)
    for i in range(3):
        outils.rateau((i - 1) * 0.753, 0.079, -0.048, (-0.082, 0.031, 0.091)[i])
    # Paille éparse en bord de litière, la ruelle centrale demeure nue.
    for i in range(322):
        x, z = l.rng.uniform(-8.455, 8.817), l.rng.uniform(-1.514, 2.618)
        if abs(x) < 1.351:
            continue
        p = m.p(x, 0.013, z)
        m.m.poutre(
            p,
            p + m.u * l.rng.uniform(-0.165, 0.169) + m.v * l.rng.uniform(0.076, 0.224),
            0.006,
            l.rng.choice(FANES),
            CHAUME,
            0.014,
        )
    for x in (-7.764, 0, 4.093):
        Artisan(l, x, -0.643 if x > 0 else -1.274).suspension(2.508, 3.151)


def potier(l):
    Artisan(l, -3.268, -0.536).tournette()
    Artisan(l, -3.149, 0.65, angle=0.16).siege(0, 0, 0.563, "ac5e34", False)
    Artisan(l, -5.572, -0.102, angle=-pi / 2).engobes()
    Artisan(l, -3.944, -3.257).dressoir(4.151, 4)
    Artisan(l, 1.31, -3.296).dressoir(3.612, 3)
    Artisan(l, 4.774, -2.877, angle=0.167).coffre(1.671)
    Artisan(l, 4.26, 0.102).chemin(3.72, 3.491, l.ton)
    Artisan(l, 5.214, 2.418).lit(INDIGO, 1.355)
    Artisan(l, 5.403, 1.115, angle=0.038).claustra(2.156, 1.902, INDIGO)
    Artisan(l, 3.009, 3.017, angle=pi).coffre()
    Artisan(l, 5.911, -0.618, angle=pi / 2).bibliotheque(1.706, "linge")
    Artisan(l, 3.291, -0.307, angle=0.14).gueridon(2, VERT, False)
    banc = Artisan(l, -3.876, 2.747)
    banc.table(3.738, 0.873, 0.716)
    for i in range(6):
        banc.poterie(
            -1.395 + 0.568 * i,
            0.716,
            (-1) ** i * 0.164,
            [0.461, 0.581, 0.449, 0.293, 0.516, 0.453][i],
            VERNIS[i],
            i % 2,
        )
    Artisan(l, -5.778, 1.928).fleurs(0, 0, 0, INDIGO, True)


def verger(l):
    Artisan(l, -4.511, -0.896, angle=-0.087).pressoir()
    for i, (x, z) in enumerate(
        (
            (-6.483, -3.031),
            (-5.094, -3.056),
            (-3.71, -3.015),
            (-2.337, -3.051),
            (-6.816, 0.766),
            (-6.898, 1.564),
        )
    ):
        poste = Artisan(l, x, z, angle=0.176 if i > 3 else 0.033)
        poste.cueillette(0, 0, 0, True)
        poste.appui((0, 0.149, 0), (1.194, 0.298, 0.714))
    Artisan(l, -6.816, -1.831).tonneau(1.088)
    for x, z, h in (
        (-5.784, 3.005, 1.022),
        (-4.818, 3.08, 0.876),
        (-3.747, 3.017, 1.174),
        (-2.821, 2.816, 0.802),
        (-4.403, 2.012, 0.936),
        (6.663, -2.863, 1.188),
    ):
        Artisan(l, x, z).tonneau(h)
    service = Artisan(l, 0.438, -3.219)
    service.table(3.367, 0.822, 0.903)
    for i in range(5):
        service.poterie(-1.335 + i * 0.319, 0.903, 0.012, 0.357, VERNIS[i], 1)
    service.cueillette(1.029, 0.903, 0)
    Artisan(l, 4.127, -0.902, angle=0.175).repas(2.674)
    Artisan(l, 4.222, -3.526).bibliotheque(3.108, "vaisselle")
    Artisan(l, 6.426, 2.579, angle=-0.058).lit("6f923a", 1.303)
    Artisan(l, 5.219, 2.447, angle=pi / 2).claustra(2.382, 2.126, "557249")
    Artisan(l, 6.212, 0.876, angle=-0.32).petit_meuble(ROUGE)
    Artisan(l, 3.856, 2.988).coffre(1.992)
    Artisan(l, 4.438, 1.619).chemin(2.542, 1.358, l.ton)
    Artisan(l, 2.194, 3.006).fleurs(0, 0, 0, ROUGE)


def reprises(l):
    if l.id == "maison-est":
        Artisan(l, 3.351, l.b - 0.28, angle=pi).fresque(1.798, 1.123, 1)
        Artisan(l, -4.607, 2.566, True).petit_meuble(ROUGE)
        broderie = Artisan(l, -l.a + 0.34, 2.426, True, -pi / 2)
        broderie.tambour(-0.41, 1.556, 0, 0.32, ROUGE)
        broderie.tambour(0.265, 1.825, 0, 0.238, INDIGO)
        broderie.tambour(0.229, 1.219, 0, 0.209, "976123")
        Artisan(l, -1.951, 2.419, True, -pi / 2).claustra(2.332, 2.051, "8e4a5e")
        Artisan(l, -l.a + 0.313, 0.162, True, -pi / 2).sechoir(1.81, 1.979)

    elif l.id == "objets-h":
        bureau = Artisan(l, -3.833, 3.329)
        bureau.poterie(-0.047, 0.698, -0.025, 0.295, INDIGO, 1)
        Artisan(l, 4.924, 3.169, True).petit_meuble(VERT)
        Artisan(l, l.a - 0.298, -1.56, True, pi / 2).fresque(2.043, 1.22, 2)
    elif l.id == "auberge-h":
        Artisan(l, -8.512, -3.824, True, -pi / 2).sechoir(1.284, 2.131)
        Artisan(l, 5.474, 4.359, True).petit_meuble(ROUGE)
        for s in (-1, 1):
            Artisan(l, 2.34 * s, 3.141, True, -s * pi / 2).fresque(1.634, 1.594, 0 if s > 0 else 1)
        Artisan(l, -4.996, 4.355, True).petit_meuble(INDIGO)
        Artisan(l, 2.04, 3.096, True, pi / 2).sechoir(1.892, 2.175)
        Artisan(l, -2.035, 3.163, True, -pi / 2).fresque(1.714, 1.381, 2)


def completer(l):
    amenagements = {
        "restaurant": restaurant,
        "armes-h": armurerie,
        "logement": logement,
        "etable": etable,
        "maison-sud": fournil,
        "maison-ouest": potier,
        "maison-verger": verger,
    }
    if l.id not in amenagements:
        reprises(l)
        return
    amenagements[l.id](l)
    if l.id == "etable":
        return
    for s in (-1, 1):
        p = Artisan(l, s * l.a * 0.547, 0.966)
        p.suspension(min(l.etage - 1.11, 2.672), l.etage - 0.58)
        if l.haut:
            # La traverse du lit occupe le volume sous la panne de gauche.
            x = -3.135 if l.id == "logement" and s < 0 else s * l.a * 0.524
            Artisan(l, x, 1.85, True).suspension(l.e - l.etage - 0.814, l.e - l.etage - 0.168)
    if l.id == "restaurant":
        Artisan(l, 0, 1.371).suspension(2.313, l.etage - 0.578)
        Artisan(l, 0, 1.206, True).suspension(2.271, l.e - l.etage - 0.158)
