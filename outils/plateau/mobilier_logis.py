"""Mobilier commun et aménagement des trois premiers intérieurs d'Horunka, en mètres."""

from math import cos, sin, pi, tau

from maillage import (
    Y,
    V,
    BLOC,
    BOIS,
    CHAUX,
    ÉTOFFE,
    GRÈS,
    LAITON,
    ÉMAIL,
    CUIVRE,
    FER,
    FEU,
    LAMPE,
    TERRE,
    GRAVURE,
    FRUIT,
    PATE,
    TOILE,
    rotation,
    melange,
)
from maisons import CHENE, NOYER, LIN, OR

NOIR = "39282d"
MIEL = "ce8c54"
CLAIR = "f1ce95"
VERT = "388670"
INDIGO = "3b5981"
ROUGE = "a14139"
TISSUS = ("df9261", "efc283", "ba5b5f", "7991ad", "499481", "8d5674")
VERNIS = ("548a85", "6e91b0", "db9562", "7faa61", "944d55", "d5b16b")


class Poste:
    """Meuble, accessoires et volume de contact partagent le même repère."""

    def __init__(self, logis, x, z, etage=False, angle=0.0):
        self.l = logis
        self.m = logis.meubles
        self.r = logis.rng
        self.h = logis.etage if etage else 0.45
        self.o = V((x, self.h, z))
        self.angle = angle
        self.axes = rotation(angle)
        self.u, _, self.v = self.axes

    def p(self, x, y, z):
        return self.o + x * self.u + y * Y + z * self.v

    def bois(self, q, taille, ton=CHENE, mat=BOIS, k=None, coupe=0.016):
        if k is None:
            self.m.bloc(self.p(*q), taille, ton, mat, self.axes)
        else:
            self.m.taille_douce(self.p(*q), taille, ton, mat, self.axes, k=k, coupe=coupe)

    def ombre(self, x, z, w, d, force=0.36, fondu=0.242):
        # Pied du meuble. Une seule surface adoucie par le matériau de contact.
        p = self.p(x, 0.005, z)
        uv = [(0.0, 0.0), (0.0, 1.0), (1.0, 1.0), (1.0, 0.0)]
        sommets = [
            p + (u - 0.5) * (w + 2 * fondu) * self.u + (v - 0.5) * (d + 2 * fondu) * self.v for u, v in uv
        ]
        self.l.ombres.face(sommets, (force, w / (w + 2 * fondu), d / (d + 2 * fondu)), uv=uv)

    def appui(self, q, taille):
        self.l.collision(self.p(*q), taille, angle=self.angle)
        if q[1] - taille[1] / 2 < 0.16:
            self.ombre(q[0], q[2], taille[0] * 0.79, taille[2] * 0.82)

    def pied(self, x, z, h, r=0.048, couleur=NOYER):
        self.ombre(x, z, r, r, 0.481, 0.137)
        self.m.fut(self.p(x, 0, z), self.p(x, h, z), r * 0.71, r * 1.1, couleur, BOIS, 8)
        for y in (0.057, h - 0.155):
            self.m.fut(self.p(x, y, z), self.p(x, y + 0.048, z), r * 1.39, r * 1.22, MIEL, GRAVURE, 8)

    def tapis(self, w, d, teinte):
        # Liserés, frise de losanges et rosace centrale au-dessus des lames.
        self.bois((0, 0.009, 0), (w, 0.016, d), teinte, ÉTOFFE)
        for s in (-1, 1):
            for marge, ep, c in ((0.046, 0.02, CLAIR), (0.122, 0.065, NOYER), (0.225, 0.02, CLAIR)):
                self.bois((0, 0.017, s * (d / 2 - marge)), (w - 2 * marge, 0.004, ep), c, ÉTOFFE)
                self.bois((s * (w / 2 - marge), 0.017, 0), (ep, 0.004, d - 2 * marge + ep), c, ÉTOFFE)
            for i in range(round(w / 0.079)):
                self.bois(
                    (-w / 2 + 0.034 + i * 0.079, 0.008, s * (d / 2 + 0.021)),
                    (0.026, 0.012, 0.072),
                    CLAIR,
                    ÉTOFFE,
                )
            for i in range(1, int(w / 0.293)):
                q = self.p(-w / 2 + i * w / int(w / 0.293), 0.022, s * (d / 2 - 0.122))
                self.m.bloc(q, (0.086, 0.004, 0.086), CLAIR, ÉTOFFE, rotation(pi / 4 + self.angle))
        r = min(w, d) * 0.327
        for i in range(8):
            a = i * tau / 8 + self.angle
            milieu = self.p(0, 0.021 + i * 0.0003, 0)
            u, _, v = rotation(a)
            for couleur, f, y in ((CLAIR, 1.0, 0.0), (teinte, 0.74, 0.004)):
                p = milieu + y * Y + u * r * 0.53
                points = (
                    p - u * r * 0.43 * f,
                    p + v * r * 0.156 * f,
                    p + u * r * 0.43 * f,
                    p - v * r * 0.156 * f,
                )
                self.m.face(points, couleur, ÉTOFFE)
        self.m.fut(self.p(0, 0.018, 0), self.p(0, 0.028, 0), 0.118, 0.118, CLAIR, ÉTOFFE, 8)

    def siege(self, x, z, largeur, ton, dossier=True):
        self.appui((x, 0.267, z), (largeur, 0.534, 0.456))
        for t in (-1, 1):
            u = x + t * (largeur / 2 - 0.079)
            for k in (-1, 1):
                self.pied(u, z + k * 0.168, 0.431, 0.039)
            if dossier:
                self.bois((u, 0.702, z + 0.191), (0.065, 0.622, 0.073), CHENE, BOIS, 1)
        if dossier:
            for h in (0.767, 0.893):
                self.bois((x, h, z + 0.191), (largeur - 0.079, 0.097, 0.065), MIEL, GRAVURE, 0)
            self.appui((x, 0.699, z + 0.19), (largeur, 0.454, 0.084))
        self.bois((x, 0.428, z), (largeur, 0.077, 0.479), CHENE, BOIS, 0)
        self.bois((x, 0.487, z), (largeur - 0.058, 0.084, 0.413), ton, ÉTOFFE, 0, 0.039)

    def table(self, w, d, h=0.816, comptoir=False):
        self.appui((0, h / 2, 0), (w, h, d))
        for s in (-1, 1):
            for t in (-1, 1):
                self.pied(s * (w / 2 - 0.131), t * (d / 2 - 0.103), h - 0.084, 0.071)
            self.bois((0, h - 0.173, s * (d / 2 - 0.089)), (w - 0.137, 0.174, 0.104), NOYER, GRAVURE, 0)
            self.bois((s * (w / 2 - 0.114), h - 0.169, 0), (0.143, 0.149, d - 0.184), CHENE, BOIS, 2)
        for j in range(4):
            self.bois(
                (0, h - 0.053, (j - 1.5) * d / 4),
                (w, 0.106, d / 4 - 0.003),
                melange(MIEL, self.r.uniform(0.83, 1.08)),
                BOIS,
                0,
                0.009,
            )
        if comptoir:
            self.bois((0, h / 2 - 0.062, 0), (w - 0.221, h - 0.177, d - 0.164), CHENE, BOIS)
            self.bois((0, 0.113, 0), (w - 0.105, 0.156, d - 0.061), NOYER, GRAVURE, 0)
            for i in range(5):
                x = (w - 0.32) * (i - 2) / 5
                self.bois(
                    (x, h / 2, d / 2 - 0.071), ((w - 0.32) / 5 - 0.033, h - 0.557, 0.087), self.l.ton, BOIS, 2
                )
                self.m.bloc(
                    self.p(x, h / 2, d / 2 - 0.021),
                    (0.129, 0.129, 0.019),
                    OR,
                    LAITON,
                    ((self.u + Y).normalized(), (Y - self.u).normalized(), self.v),
                )

    def pot(self, x, h, z, t, ton, type_pot="bouteille"):
        # Les hauteurs des profils incluent la lèvre, le bouchon dépasse.
        formes = {
            "bouteille": (
                (0, 0.194),
                (0.083, 0.281),
                (0.391, 0.297),
                (0.622, 0.137),
                (0.821, 0.116),
                (0.855, 0.151),
                (0.94, 0.149),
                (0.954, 0.105),
                (1.05, 0.106),
            ),
            "pichet": (
                (0, 0.218),
                (0.129, 0.303),
                (0.435, 0.399),
                (0.77, 0.245),
                (0.91, 0.212),
                (1.0, 0.265),
            ),
            "bol": (
                (0, 0.564),
                (0.126, 0.59),
                (0.378, 0.917),
                (0.861, 1.1),
                (1.0, 1.16),
                (1.0, 0.996),
                (0.48, 0.809),
            ),
            "gobelet": (
                (0, 0.33),
                (0.116, 0.396),
                (0.887, 0.443),
                (0.906, 0.473),
                (1.0, 0.475),
                (1.0, 0.396),
                (0.869, 0.39),
            ),
        }
        profil = formes[type_pot]
        p = self.p(x, h, z)
        for i, ((a, r), (b, s)) in enumerate(zip(profil, profil[1:])):
            if a == b:
                b -= 0.002
            couleur, mat = ton, ÉMAIL
            if type_pot == "bouteille" and i >= 6:
                couleur, mat = MIEL, BOIS
            elif i == len(profil) - 4 or i == 0:
                couleur, mat = CLAIR, TERRE
            self.m.fut(p + Y * t * a, p + Y * t * b, r * t, s * t, couleur, mat, 12, False)
        if type_pot in ("bol", "gobelet"):
            self.m.fut(
                p + Y * t * 0.395,
                p + Y * t * (0.66 if type_pot == "bol" else 0.873),
                t * 0.767 if type_pot == "bol" else t * 0.392,
                t * 0.899 if type_pot == "bol" else t * 0.396,
                "d09246" if type_pot == "bol" else "763e2a",
                ÉMAIL,
                12,
            )
        else:
            self.m.fut(
                p + Y * t * 0.916,
                p + Y * t * profil[-1][0],
                t * 0.08,
                t * profil[-1][1],
                MIEL if type_pot == "bouteille" else NOIR,
                BOIS,
                12,
            )
        if type_pot == "pichet":
            for j in range(8):

                def point(k):
                    return p + t * (
                        Y * (0.627 + 0.247 * cos(k * pi / 8)) + self.u * (0.244 + 0.306 * sin(k * pi / 8))
                    )

                self.m.poutre(point(j), point(j + 1), 0.073 * t, ton, ÉMAIL)

    def bougie(self, x, h, z, hauteur=0.186):
        p = self.p(x, h, z)
        self.m.fut(p, p + Y * 0.028, 0.117, 0.113, OR, LAITON, 12)
        self.m.fut(p + Y * 0.028, p + Y * hauteur, 0.049, 0.045, "fff1cc", ÉTOFFE, 10)
        self.m.boule(p + Y * (hauteur + 0.038), (0.023, 0.047, 0.023), "ffd777", LAMPE, 8, 4)

    def suspension(self, hauteur, plafond):
        p = self.p(0, hauteur, 0)
        self.m.fut(p, self.p(0, plafond, 0), 0.013, 0.018, NOIR, FER, 6)
        for h in (-0.153, 0.143):
            self.m.fut(p + Y * h, p + Y * (h + 0.03), 0.167, 0.154, NOYER, FER, 8)
        self.m.fut(p + Y * 0.173, p + Y * 0.272, 0.152, 0.031, OR, CUIVRE, 8)
        self.m.fut(p - Y * 0.146, p + Y * 0.144, 0.113, 0.128, "ffe0a2", LAMPE, 8)
        for s in (-1, 1):
            for t in (-1, 1):
                q = p + 0.095 * (self.u * s + self.v * t)
                self.m.fut(q - 0.146 * Y, q + 0.15 * Y, 0.012, 0.012, OR, LAITON, 6)
        # Placer la source dans le verre. Un point juste sous le culot
        # brûlait le laiton et les objets situés à hauteur d'œil.
        self.l.lumiere(p, "ffdaaa", 4.93, 0.934)

    def livre(self, x, h, z, ton, ouvert=False, taille=1.0, guide=False, herbier=False):
        p = self.p(x, h, z)
        if ouvert:
            for s in (-1, 1):
                u = (self.u + Y * s * 0.154).normalized()
                y = self.v.cross(u)
                axes = (u, y, self.v)
                q = p + u * s * 0.166 * taille
                self.m.bloc(q + Y * 0.018, (0.334 * taille, 0.038, 0.416 * taille), ton, BOIS, axes)
                self.m.bloc(q + Y * 0.049, (0.315 * taille, 0.043, 0.393 * taille), "ffe6bb", ÉTOFFE, axes)
                if herbier and s > 0:
                    self.planche_botanique(q + Y * 0.073, u, y, taille)
                    continue
                if guide and s > 0:
                    # Croquis en perspective sur la page de droite. Le nord est en haut.
                    self.vignette(q + Y * 0.073, u, y, taille)
                    continue
                for j in range(11):
                    long = self.r.uniform(0.126, 0.217) * taille
                    self.m.bloc(
                        q
                        + Y * 0.072
                        + self.v * taille * (0.024 * j - 0.096)
                        - u * (0.123 * taille - long / 2),
                        (long, 0.004, 0.007),
                        NOYER,
                        axes=axes,
                    )
                self.m.bloc(
                    q + Y * 0.072 - self.v * 0.146 * taille, (0.129 * taille, 0.005, 0.035), ROUGE, axes=axes
                )
            self.bois((x, h + 0.078, z + taille * 0.054), (0.019, 0.005, 0.362 * taille), ROUGE, ÉTOFFE)
            return
        self.bois((x, h + 0.027, z), (0.219, 0.039, 0.287), LIN, ÉTOFFE)
        for t in (0.006, 0.052):
            self.bois((x, h + t, z), (0.235, 0.011, 0.304), ton, BOIS)
        self.bois((x - 0.114, h + 0.028, z), (0.024, 0.058, 0.304), ton, GRAVURE)
        self.bois((x + 0.015, h + 0.059, z), (0.109, 0.004, 0.125), OR, LAITON)
        self.bois((x + 0.015, h + 0.062, z), (0.086, 0.004, 0.104), ton, BOIS)
        self.bois((x + 0.015, h + 0.066, z), (0.05, 0.004, 0.037), LIN, ÉTOFFE)

    def planche_botanique(self, p, u, y, t):
        """Feuilles pressées et fixées sur le feuillet droit."""

        def sur(a, b, c=0):
            return p + (a * u + b * self.v) * t + y * c

        self.m.poutre(sur(-0.059, 0.128, 0.004), sur(0.047, -0.157, 0.004), 0.005, "4b6938", ÉTOFFE, 0.007)
        for i in range(7):
            a, b = -0.041 + 0.01 * i, 0.076 - 0.031 * i
            s = 1 if i % 2 else -1
            base = sur(a, b, 0.006)
            pointe = sur(a + 0.092 * s, b - 0.064, 0.006)
            for j in (-1, 1):
                self.m.face(
                    [base, sur(a + 0.046 * s + j * 0.012, b - 0.031 + j * 0.026, 0.008), pointe],
                    "366147" if j > 0 else "769348",
                    ÉTOFFE,
                )
        for i in range(5):
            q = sur(0.047 + 0.021 * cos(i * tau / 5), -0.145 + 0.021 * sin(i * tau / 5), 0.008)
            self.m.boule(q, (0.022, 0.006, 0.022), ROUGE, ÉTOFFE, 6, 3)

    def vignette(self, p, u, y, t):
        """Un itinéraire illustré, sans prétendre restituer une planche du guide."""

        def point(a, b, c=0):
            return p + (a * u + b * self.v) * t + y * c

        axes = (u, y, self.v)
        self.m.bloc(p, (0.266 * t, 0.004, 0.314 * t), "d6cc97", ÉTOFFE, axes)
        for a, b in ((-0.082, -0.081), (-0.058, -0.118), (-0.031, -0.094), (0.081, 0.062), (-0.105, -0.051)):
            self.m.fut(point(a, b, 0.004), point(a, b, 0.007), 0.026 * t, 0.023 * t, "4a8051", ÉTOFFE, 9)
        chemin = [
            point(a, b, 0.009)
            for a, b in ((-0.095, 0.137), (-0.063, 0.051), (0.029, 0.006), (0.022, -0.076), (0.072, -0.137))
        ]
        self.m.courbe(chemin, 0.005, ROUGE, ÉTOFFE, 6)
        for a, b in [(-0.016, 0.031), (0.058, -0.024), (0.01, -0.062), (-0.049, 0.091)]:
            self.m.bloc(point(a, b, 0.011), (0.027 * t, 0.004, 0.021 * t), NOYER, GRAVURE, axes)
        for i in range(8):
            a = tau * i / 8
            o = point(0.081, 0.107, 0.008)
            r = (0.039 if i % 2 == 0 else 0.024) * t
            self.m.poutre(o, o + r * (u * sin(a) + self.v * cos(a)), 0.004, INDIGO, ÉTOFFE, 0.007)

    def ecritoire(self, guides=False, herbier=False):
        self.table(2.24, 0.978, 0.906, True)
        self.livre(-0.174, 0.91, 0.083, VERT, True, 1.28, guides, herbier)
        for x, z, n in ((0.454, -0.196, 4), (0.779, 0.129, 3), (-0.743, 0.192, 2)):
            for i in range(n):
                self.livre(x + i * 0.009, 0.906 + i * 0.058, z, INDIGO if guides else self.r.choice(TISSUS))
        self.pot(-0.773, 0.906, -0.186, 0.226, VERT, "gobelet")
        for i in range(3):
            p = self.p(-0.772, 1.119, -0.188)
            d = Y * 0.294 + self.u * (i - 1) * 0.154 + self.v * self.r.uniform(-0.089, 0.014)
            self.m.fut(p, p + d, 0.009, 0.004, NOYER, BOIS, 6)
            for s in (-1, 1):
                self.m.face([p + d * 0.28, p + d * 0.67 + self.u * 0.042 * s, p + d * 1.097], CLAIR, ÉTOFFE)
        self.bougie(0.924, 0.906, -0.216, 0.274)
        if guides:
            # Rose des chemins incrustée sur le devant du présentoir.
            q = self.p(0, 0.482, 0.516)
            self.m.fut(q, q + self.v * 0.027, 0.222, 0.222, NOYER, GRAVURE, 24)
            self.m.fut(q + self.v * 0.028, q + self.v * 0.041, 0.201, 0.201, INDIGO, ÉMAIL, 24)
            q += self.v * 0.043
            for i in range(8):
                a = i * tau / 8
                u, v = self.u * cos(a) + Y * sin(a), Y * cos(a) - self.u * sin(a)
                self.m.face(
                    [q - v * 0.036, q + u * (0.177 if i % 2 == 0 else 0.121), q + v * 0.036], OR, LAITON
                )

    def bibliotheque(self, w, style):
        self.appui((0, 1.036, 0), (w, 2.073, 0.506))
        for s in (-1, 1):
            self.bois((s * (w / 2 - 0.041), 1.042, 0), (0.092, 2.081, 0.504), CHENE, BOIS, 1)
        self.bois((0, 1.026, -0.219), (w, 2.036, 0.05), NOYER, BOIS)
        for j in range(6):
            h = 0.117 + j * 0.387
            self.bois((0, h - 0.033, 0), (w + 0.069, 0.065, 0.546), MIEL if j < 5 else CHENE, BOIS, 0)
            if j == 5:
                continue
            if style == "linge" or (style == "reserve" and j < 2):
                n = int(w / 0.55)
                for i in range(n):
                    for k in range(self.r.randrange(2, 5)):
                        x = (w - 0.22) * ((i + 0.5) / n - 0.5)
                        self.bois(
                            (x, h + 0.038 + k * 0.076, 0.013),
                            ((w - 0.248) / n - 0.054, 0.076, 0.385),
                            self.r.choice(TISSUS),
                            ÉTOFFE,
                            0,
                            0.03,
                        )
                        self.bois(
                            (x + 0.063, h + 0.038 + k * 0.076, 0.206), (0.059, 0.073, 0.008), LIN, ÉTOFFE
                        )
            elif style == "livres" or (style == "reserve" and j == 3):
                x = -w / 2 + 0.145
                while x < w / 2 - 0.17:
                    t, r = self.r.uniform(0.183, 0.292), self.r.uniform(0.047, 0.097)
                    self.bois((x, t / 2 + h, 0.036), (r, t, 0.293), self.r.choice(TISSUS), BOIS, 1, 0.007)
                    for y in (h + 0.042, h + t - 0.045):
                        self.bois((x, y, 0.186), (r * 0.9, 0.013, 0.008), OR, LAITON)
                    x += r + 0.012
            else:
                n = int(w / 0.334)
                for i in range(n):
                    if self.r.random() < 0.095:
                        continue
                    u = (w - 0.207) * ((i + 0.5) / n - 0.5)
                    couleur = (
                        VERNIS[(j + i // 3) % len(VERNIS)] if style == "fioles" else self.r.choice(VERNIS)
                    )
                    # Donner du rythme aux travées. Faïence empilée, timbales ou
                    # bouteilles de deux tailles avec une étiquette en parchemin.
                    if style == "vaisselle" and (j + i) % 3 != 0:
                        if i % 2:
                            for k in range(2):
                                self.pot(u, h, 0.115 - 0.211 * k, 0.153, couleur, "gobelet")
                        else:
                            for k in range(3 + (i + j) % 3):
                                p = self.p(u, h + 0.026 * k, 0.03)
                                self.m.fut(p, p + Y * 0.023, 0.094, 0.139, couleur, ÉMAIL, 16)
                                self.m.fut(p + Y * 0.023, p + Y * 0.026, 0.126, 0.112, LIN, ÉMAIL, 16)
                        continue
                    if style == "fioles" and (j + i) % 3 == 1:
                        for k in (-1, 1):
                            v = 0.172 + 0.039 * ((i + j + k) % 2)
                            x = u + 0.069 * k
                            self.pot(x, h, 0.066 + k * 0.021, v, couleur)
                            p = self.p(x, h + v * 0.193, 0.066 + k * 0.021)
                            self.m.fut(p, p + 0.036 * Y, v * 0.307, v * 0.307, LIN, ÉTOFFE, 12, False)
                        continue
                    self.pot(
                        u,
                        h,
                        self.r.uniform(-0.02, 0.118),
                        self.r.uniform(0.176, 0.291),
                        couleur,
                        "bouteille" if style == "fioles" or i % 3 == 0 else "pichet",
                    )

    def repas(self, w):
        self.table(w, 1.196)
        self.bois((0, 0.821, 0), (w + 0.026, 0.011, 0.37), self.l.ton, TOILE)
        for s in (-1, 1):
            self.bois((s * (w / 2 + 0.009), 0.667, 0), (0.011, 0.317, 0.37), self.l.ton, TOILE)
            self.siege(0, 0.971 * s, w - 0.439, self.l.ton, False)
            for j in range(int(w / 0.78)):
                x = w * ((j + 0.5) / int(w / 0.78) - 0.5)
                couleur = self.r.choice(VERNIS)
                self.pot(x, 0.816, 0.381 * s, 0.135, couleur, "bol")
                self.pot(x + s * 0.223, 0.816, 0.301 * s, 0.168, MIEL, "gobelet")
                for k in range(3):
                    self.m.boule(
                        self.p(x + self.r.uniform(-0.058, 0.053), 0.922, s * 0.38 + 0.042 * (k - 1)),
                        (0.029, 0.016, 0.028),
                        self.r.choice([ROUGE, VERT, CLAIR]),
                        FRUIT,
                    )
        for x in (-0.11, 0.09, 0.24):
            self.m.boule(self.p(x, 0.891, 0.035), (0.145, 0.078, 0.109), "dda252", PATE, 12, 6)
        self.pot(-w * 0.348, 0.827, 0, 0.317, INDIGO, "pichet")
        self.bougie(w * 0.336, 0.827, 0)

    def lit(self, ton, largeur=1.467):
        self.appui((0, 0.348, 0), (largeur + 0.132, 0.697, 2.13))
        for s in (-1, 1):
            self.bois((0, 0.452, s * 1.034), (largeur + 0.147, 0.361, 0.124), CHENE, BOIS, 0)
            self.bois((s * largeur / 2, 0.398, 0), (0.137, 0.196, 2.051), NOYER, BOIS, 2)
            for t in (-1, 1):
                h = 1.05 if t > 0 else 0.691
                self.bois((s * largeur / 2, h / 2, t * 1.027), (0.143, h, 0.143), CHENE, GRAVURE, 1)
                self.m.boule(
                    self.p(s * largeur / 2, h + 0.017, t * 1.027), (0.096, 0.09, 0.096), MIEL, BOIS, 10, 5
                )
        self.bois((0, 0.744, 1.034), (largeur, 0.378, 0.12), MIEL, BOIS, 0)
        self.bois((0, 0.931, 1.034), (largeur + 0.096, 0.061, 0.159), NOYER, GRAVURE, 0)
        self.bois((0, 0.54, 0), (largeur - 0.06, 0.24, 1.991), LIN, ÉTOFFE, 0, 0.101)
        # Le dessus de lit se courbe sur les côtés. Les points des losanges
        # reprennent le relief du matelassage sans flotter au-dessus du tissu.
        n = 32
        a = (largeur - 0.021) / 2

        def drap(i, j, relief=0):
            x = i / n * 2 - 1
            z = j / 20
            piqure = 0.018 * abs(sin(pi * (x * 3 + z * 4)) * sin(pi * (x * 3 - z * 4)))
            y = 0.731 - 0.055 * x**8 + piqure + 0.006 * cos(4 * pi * z + 2.13 * x)
            return self.p(a * x, y + relief, 1.411 * z - 0.979)

        for i in range(n):
            for j in range(20):
                rang = j in (2, 4, 16)
                teinte = CLAIR if rang else melange(ton, 1.0 + 0.046 * sin(i))
                points = [drap(u, v) for u, v in ((i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j))]
                uv = [(x / n, y / 20) for x, y in ((i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j))]
                self.m.face(points, teinte, ÉTOFFE, uv=uv)
            for k in (0, 20):
                if k:
                    p, q = drap(i + 1, k), drap(i, k)
                else:
                    p, q = drap(i, k), drap(i + 1, k)
                self.m.face([p, q, q - Y * 0.106, p - Y * 0.106], ton, ÉTOFFE)
        for i in (0, n):
            for j in range(20):
                p, q = drap(i, j), drap(i, j + 1)
                u = self.u * (0.039 if i else -0.039)
                v = p + u * (1.0 + 0.31 * sin(j * 1.7)) - Y * (0.207 + 0.027 * cos(j * 1.7))
                w = q + u * (1.0 + 0.31 * sin((j + 1) * 1.7)) - Y * (0.207 + 0.027 * cos((j + 1) * 1.7))
                self.m.face(
                    [p, q, w, v] if i else [q, p, v, w], ton if j not in (2, 4, 16) else CLAIR, ÉTOFFE
                )
                self.m.poutre(v, w, 0.015, MIEL, ÉTOFFE)
        self.bois((0, 0.749, 0.371), (largeur, 0.097, 0.192), "ffe8c9", ÉTOFFE, 0, 0.043)
        self.bois((0, 0.788, 0.341), (largeur - 0.069, 0.026, 0.032), ton, ÉTOFFE, 0, 0.011)
        for i in range(-3, 4):
            j = (1 + i * 0.265) * n / 2
            q = drap(j, 3, 0.009)
            for k in range(4):
                t = k * pi / 2
                self.m.face(
                    [
                        q,
                        drap(j + 1.23 * sin(t), 3 + 0.73 * cos(t), 0.007),
                        drap(j + 1.23 * cos(t), 3 - 0.73 * sin(t), 0.007),
                    ],
                    MIEL if k % 2 else LIN,
                    ÉTOFFE,
                )
        for s in (-1, 1):
            self.m.boule(
                self.p(largeur * s * 0.224, 0.719, 0.723),
                (0.238 * largeur, 0.132, 0.263),
                "fff3dc",
                ÉTOFFE,
                14,
                7,
            )

    def coffre(self, w=1.33):
        self.appui((0, 0.354, 0), (w, 0.711, 0.689))
        self.bois((0, 0.316, 0), (w, 0.543, 0.667), CHENE, BOIS, 0)
        self.bois((0, 0.611, 0), (w + 0.031, 0.174, 0.685), MIEL, BOIS, 0, 0.047)
        for s in (-1, 1):
            self.bois((s * w * 0.366, 0.364, 0), (0.079, 0.692, 0.707), NOYER, FER, 0)
            for h in (0.117, 0.506, 0.647):
                self.m.boule(self.p(s * w * 0.366, h, 0.36), (0.017,) * 3, OR, LAITON)
        self.bois((0, 0.51, 0.353), (0.178, 0.229, 0.052), OR, LAITON, 2)
        self.m.boule(self.p(0, 0.533, 0.382), (0.029,) * 3, NOIR, FER)

    def foyer(self):
        h = self.l.etage - self.h
        largeur = 2.203 if self.l.id == "auberge-h" else 1.674
        self.appui((0, h / 2, 0), (largeur + 0.14, h, 1.116))
        self.appui((0, 0.187, 0.654), (largeur + 0.208, 0.374, 0.268))
        self.bois((0, 0.131, 0.072), (largeur + 0.186, 0.258, 1.239), "c69575", BLOC, 0, 0.049)
        self.bois((0, 0.767, -0.307), (largeur, 1.292, 0.369), NOIR, BLOC)
        for s in (-1, 1):
            self.bois((s * (largeur / 2 - 0.175), 0.775, 0.0), (0.328, 1.154, 0.976), "96674e", BLOC)
            self.m.fut(
                self.p(s * 0.418, 0.241, 0.491), self.p(s * 0.418, 0.551, 0.491), 0.029, 0.024, NOIR, FER, 8
            )
            self.m.boule(self.p(s * 0.418, 0.569, 0.491), (0.039,) * 3, OR, LAITON)
        for y in (0.353, 0.478):
            self.bois((0, y, 0.507), (0.897, 0.038, 0.04), NOIR, FER)
        self.bois((0, 1.594, 0), (largeur - 0.139, 0.566, 0.936), "dfbd9e", BLOC)
        self.bois((0, (1.762 + h) / 2, -0.011), (0.947, h - 1.752, 0.932), "e1c4a4", BLOC)
        for t in (-1, 1):
            for i in range(5):
                self.bois(
                    (t * (largeur / 2 - 0.173), 0.359 + i * 0.221, 0),
                    (0.353, 0.213, 0.993),
                    self.r.choice(["c5987a", "cda586", "dcbda0"]),
                    GRÈS,
                    2,
                    0.029,
                )
            for x in (0.25, 0.66):
                self.bois(
                    (t * x * (largeur / 2 - 0.132), 1.436, 0.466),
                    (largeur * 0.207, 0.212, 0.155),
                    "b78366",
                    GRÈS,
                    2,
                    0.026,
                )
        self.bois((0, 1.631, 0), (largeur + 0.152, 0.153, 1.194), NOYER, GRAVURE, 0)
        self.bois((0, 1.733, 0), (largeur + 0.241, 0.067, 1.24), MIEL, BOIS, 0)
        self.bois((0, 0.264, 0.197), (largeur - 0.496, 0.064, 0.703), "622e24", TERRE)
        for j in range(4):
            q = self.p(0, 0.32 + j * 0.055, 0.31)
            u = self.u * 0.36 + self.v * (0.175 if j % 2 else -0.164)
            self.m.fut(q - u, q + u, 0.075, 0.067, NOIR, BOIS, 8)
        for j in range(13):
            p = self.p(self.r.uniform(-0.4, 0.4), 0.345, self.r.uniform(0.127, 0.413))
            self.m.boule(p, (0.079, 0.067, 0.085), "fd6b2b", FEU)
        # Le jeu reprend l'animation volumétrique de la forge entre les bûches.
        self.l.atre = [round(v, 5) for v in self.p(0, 0.372, 0.24)]
        if self.l.id == "auberge-h":
            self.pot(-0.748, 1.767, 0.348, 0.389, VERT, "pichet")
            self.pot(-0.431, 1.767, 0.348, 0.269, ROUGE, "pichet")
            # Cloche sur la marmite suspendue à la crémaillère.
            q = self.p(0, 0.928, 0.174)
            self.m.boule(q, (0.329, 0.217, 0.286), "664741", TERRE, 16, 8)
            self.m.fut(q + Y * 0.103, q + Y * 0.147, 0.304, 0.31, MIEL, CUIVRE, 16)
            for s in (-1, 1):
                self.m.poutre(q + self.u * s * 0.283 + Y * 0.091, q + Y * 0.379, 0.026, NOIR, FER)
            self.m.fut(q + Y * 0.35, q + Y * 0.486, 0.023, 0.021, NOIR, FER, 7)
        else:
            self.pot(-0.532, 1.767, 0.348, 0.297, ROUGE, "pichet")
            self.livre(-0.147, 1.767, 0.322, VERT)
        for i in range(2):
            self.bougie(0.582 + i * 0.261, 1.767, 0.374, 0.248 - i * 0.081)
        self.l.lumiere(self.p(0, 0.431, 1.152), "ff953d", 3.016, 0.78)
        self.conduit()

    def conduit(self):
        haut = self.l.e - self.l.etage
        etage = Poste(self.l, self.o.x, self.o.z, True)
        etage.bois((0, haut / 2, 0), (0.947, haut, 0.932), "e1c4a4", BLOC)
        etage.bois((0, 0.168, 0), (1.026, 0.336, 1.031), NOYER, BOIS)
        etage.appui((0, haut / 2, 0), (1.026, haut, 1.031))

    def poele(self):
        # Le petit poêle émaillé de la boutique dégage la vue sur le comptoir.
        haut = self.l.etage - self.h
        self.conduit()
        self.appui((0, 0.738, 0), (1.116, 1.479, 1.116))
        self.bois((0, 0.056, 0), (1.279, 0.108, 1.221), "957561", GRÈS, 1, 0.059)
        for t in (-1, 1):
            for u in (-1, 1):
                self.pied(t * 0.326, u * 0.293, 0.328, 0.08)
        for y, h, r, c, mat in [
            (0.25, 0.116, 0.555, NOIR, FER),
            (0.354, 0.966, 0.509, "2f5471", ÉMAIL),
            (1.32, 0.096, 0.564, NOIR, FER),
            (1.416, 0.053, 0.538, MIEL, CUIVRE),
        ]:
            self.m.fut(self.p(0, y, 0), self.p(0, y + h, 0), r, r, c, mat, 16)
        for y in (0.378, 0.499, 1.15, 1.313):
            self.m.fut(self.p(0, y, 0), self.p(0, y + 0.036, 0), 0.521, 0.526, OR, LAITON, 16)
        self.bois((0, 0.827, 0.479), (0.593, 0.685, 0.17), NOIR, FER, 2, 0.078)
        self.bois((0, 0.841, 0.575), (0.448, 0.486, 0.031), "ed6321", FEU, 2, 0.064)
        for i in range(-2, 3):
            self.bois((i * 0.078, 0.841, 0.604), (0.023, 0.517, 0.026), NOIR, FER)
        self.m.fut(self.p(0, 1.43, -0.23), self.p(0, haut, -0.23), 0.131, 0.132, "995642", CUIVRE, 14)
        for y in (1.446, 1.611, haut - 0.412):
            self.m.fut(self.p(0, y, -0.23), self.p(0, y + 0.087, -0.23), 0.163, 0.158, NOIR, FER, 14)
        self.l.lumiere(self.p(0, 0.81, 1.051), "ffac53", 2.917, 0.714)
        self.pot(-0.177, 1.469, 0.153, 0.391, "639a93", "pichet")

    def suspension_ronde(self):
        # Une roue à six bras, au-dessus de la grande table, et ses attaches.
        q = self.p(0, 2.184, 0)
        centre = self.p(0, self.l.etage - self.h - 0.13, 0)
        for i in range(18):

            def point(j):
                return q + 0.791 * (self.u * cos(j * tau / 18) + self.v * sin(j * tau / 18))

            p = point(i)
            self.m.poutre(p, point(i + 1), 0.091, NOYER, GRAVURE)
            self.m.poutre(p - Y * 0.034, point(i + 1) - Y * 0.034, 0.038, OR, LAITON)
            if i % 3 == 0:
                u, v = (p - q).dot(self.u), (p - q).dot(self.v)
                self.bougie(u, 2.244, v, 0.214)
                self.m.fut(p, p + Y * 0.063, 0.082, 0.113, MIEL, CUIVRE, 12)
                self.m.poutre(p, q, 0.046, NOIR, FER)
            if i % 6 == 1:
                self.m.fut(p, centre, 0.018, 0.017, NOIR, FER, 6)
        self.m.fut(q, centre, 0.053, 0.053, NOYER, BOIS, 9)
        self.m.boule(q - 0.069 * Y, (0.127, 0.164, 0.127), OR, LAITON, 10, 6)
        self.l.lumiere(q - Y * 0.058, "ffd299", 5.185, 1.254)

    def cles(self):
        """Le tableau est réellement fixé au lambris sous l'escalier."""
        self.bois((0, 1.366, 0), (1.537, 1.132, 0.08), NOYER, BOIS, 0)
        self.bois((0, 1.37, 0.036), (1.401, 0.969, 0.033), "315554", ÉTOFFE)
        for y in (0.811, 1.871):
            self.bois((0, y, 0.046), (1.684, 0.112, 0.147), MIEL, GRAVURE, 0)
        for idx in range(8):
            x = (idx % 4 - 1.5) * 0.322
            y = 1.24 + idx // 4 * 0.434
            self.bois((x, y + 0.069, 0.065), (0.144, 0.069, 0.019), CLAIR, BOIS)
            for i in range(idx % 4 + 1):
                self.bois(
                    (x - idx % 4 * 0.013 + i * 0.026, y + 0.069, 0.079), (0.01, 0.042, 0.011), NOYER, BOIS
                )
            p = self.p(x, y, 0.112)
            self.m.fut(p - self.v * 0.079, p + self.v * 0.029, 0.015, 0.027, MIEL, LAITON, 8)
            if idx in [1, 6]:
                continue
            for j in range(8):

                def cle(a):
                    return p + 0.056 * (self.u * sin(a * pi / 4) + Y * (cos(a * pi / 4) - 1.21))

                self.m.poutre(cle(j), cle(j + 1), 0.019, OR, LAITON)
            self.bois((x, y - 0.183, 0.112), (0.022, 0.135, 0.023), OR, LAITON)
            self.bois((x + 0.033, y - 0.219, 0.112), (0.065, 0.041, 0.023), OR, LAITON)
        self.bois((0, 0.427, 0.044), (1.051, 0.579, 0.069), CHENE, GRAVURE, 0)
        for x in (-0.235, 0.235):
            self.bois((x, 0.438, 0.091), (0.416, 0.428, 0.066), NOYER, GRAVURE, 2)
            self.m.boule(self.p(x * 0.464, 0.462, 0.131), (0.041,) * 3, OR, LAITON)

    def tonneau(self, haut=1.054):
        self.appui((0, haut / 2, 0), (haut * 0.804, haut, haut * 0.804))
        for i in range(16):

            def bord(j, y, r):
                return self.o + haut * (Y * y + r * (self.u * cos(j * tau / 16) + self.v * sin(j * tau / 16)))

            ton = self.r.choice(["ac663d", "c5874b", "b97145", "9a5841"])
            for h, g, r, s in [
                (0, 0.452, 0.334, 0.414),
                (0.452, 0.64, 0.414, 0.412),
                (0.64, 1.0, 0.412, 0.334),
            ]:
                self.m.face([bord(i, h, r), bord(i, g, s), bord(i + 1, g, s), bord(i + 1, h, r)], ton, BOIS)
        for h, r, s in (
            (0.039, 0.351, 0.361),
            (0.349, 0.403, 0.418),
            (0.6, 0.42, 0.414),
            (0.904, 0.363, 0.351),
        ):
            self.m.fut(
                self.o + Y * h * haut,
                self.o + Y * (h + 0.057) * haut,
                r * haut,
                s * haut,
                "51494b",
                FER,
                16,
                False,
            )
        self.m.fut(
            self.o + Y * 0.948 * haut, self.o + Y * 0.99 * haut, 0.334 * haut, 0.331 * haut, MIEL, BOIS, 16
        )
        self.m.fut(
            self.p(0.109, 0.986 * haut, 0.049),
            self.p(0.109, 1.024 * haut, 0.049),
            0.043,
            0.049,
            NOYER,
            BOIS,
            8,
        )

    def fresque(self, largeur, base, saison=0):
        # Tissage original. Les trois plans de collines sont composés en bandes
        # continues, légèrement décalées en profondeur par rapport au fond.
        h = largeur * 0.536
        self.bois((0, base, 0), (largeur + 0.163, h + 0.157, 0.081), NOYER, GRAVURE, 2)
        self.bois((0, base, 0.048), (largeur + 0.036, h + 0.036, 0.025), OR, LAITON)
        ciel, lointain, coteau, bosquet = [
            ("e9af71", "9f6670", "426977", "255761"),
            ("c6d6c3", "73839e", "3e7796", "284a6c"),
            ("4b5692", "665681", "475074", "343263"),
            ("dca06c", "be5645", "b47c3d", "715344"),
            ("a2cdcb", "78a19e", "5a987a", "456948"),
        ][saison]
        self.bois((0, base, 0.069), (largeur, h, 0.021), ciel, ÉTOFFE)
        signe = -1 if saison % 2 else 1
        q = self.p(-largeur * 0.208 * signe, base + (0.147 + 0.026 * saison) * h, 0.082)
        self.m.fut(q, q + self.v * 0.005, 0.181 * h, 0.181 * h, "ffdf99", ÉTOFFE, 20)
        for k, ton in enumerate((lointain, coteau, bosquet)):

            def sommet(i):
                t = i / 16
                y = (
                    0.194
                    - k * 0.173
                    + 0.129 * cos(9.436 * t + k * 2.174 + saison * 0.954)
                    + 0.061 * sin(i * 1.516 + saison)
                )
                return self.p((t - 0.5) * largeur, base + y * h, 0.091 + k * 0.005)

            for i in range(16):
                p, q = sommet(i), sommet(i + 1)
                self.m.face(
                    [
                        p,
                        q,
                        self.p(((i + 1) / 16 - 0.5) * largeur, base - h * 0.5, 0.091 + k * 0.005),
                        self.p((i / 16 - 0.5) * largeur, base - h * 0.5, 0.091 + k * 0.005),
                    ],
                    ton,
                    ÉTOFFE,
                )
        for i in range(6):
            q = self.p(signe * largeur * (0.122 + i * 0.056), base - h * 0.499, 0.117)
            d = h * (0.358 + 0.202 * cos(i * 1.292))
            for j in range(3):
                x = self.u * d * (0.213 - 0.033 * j)
                p = q + Y * d * (0.064 + 0.206 * j)
                self.m.face([p - x, p + x, p + Y * d * 0.518], "213844", ÉTOFFE)

    def metier(self):
        self.appui((0, 0.933, 0), (2.468, 1.866, 1.348))
        for s in (-1, 1):
            for z, h in ((-0.51, 1.936), (0.451, 1.033)):
                self.bois((s * 1.126, h / 2, z), (0.153, h, 0.139), CHENE, BOIS, 1)
            self.bois((s * 1.126, 0.071, 0), (0.238, 0.142, 1.454), NOYER, BOIS, 2)
            self.m.poutre(
                self.p(s * 1.126, 0.798, 0.481), self.p(s * 1.126, 1.628, -0.503), 0.096, MIEL, BOIS
            )
        self.bois((0, 1.854, -0.501), (2.424, 0.096, 0.135), NOYER, BOIS, 0)
        for y, z in ((1.737, -0.455), (0.867, 0.51), (1.31, 0.042)):
            self.m.fut(self.p(-1.288, y, z), self.p(1.288, y, z), 0.072, 0.072, MIEL, GRAVURE, 12)
            self.m.fut(self.p(1.24, y, z), self.p(1.35, y, z), 0.133, 0.133, NOYER, BOIS, 10)
            self.m.fut(self.p(1.31, y + 0.067, z), self.p(1.49, y + 0.067, z), 0.039, 0.039, OR, LAITON, 8)
        for i in range(70):
            x = (i - 34.5) * 0.027
            self.m.poutre(
                self.p(x, 1.764, -0.41), self.p(x, 0.897, 0.566), 0.009, CLAIR if i % 7 else ROUGE, ÉTOFFE
            )
        for j in range(19):
            y, z = 0.896 + j * 0.0229, 0.583 - j * 0.0256
            ton = (ROUGE, ROUGE, ROUGE, CLAIR, VERT, CLAIR, ROUGE, ROUGE, ROUGE)[j % 9]
            self.bois((0, y, z), (1.904, 0.033, 0.046), ton, ÉTOFFE, 0)
        for j in range(8):
            ton = (ROUGE, CLAIR, VERT, CLAIR)[j % 4]
            self.bois((0, 0.862 - j * 0.049, 0.594), (1.904, 0.056, 0.029), ton, ÉTOFFE, 0)
        for i in range(4):
            self.m.poutre(
                self.p((i - 1.5) * 0.298, 0.21, -0.443),
                self.p((i - 1.5) * 0.298, 0.08, 0.775),
                0.084,
                MIEL,
                BOIS,
            )
        self.siege(0, 1.173, 1.157, VERT, False)

    def laine(self, w):
        self.table(w, 0.793)
        for i in range(10):
            x, z = ((i % 5) - 2) * w / 5.5, (i // 5 - 0.5) * 0.352
            p = self.p(x, 0.817, z)
            h = self.r.uniform(0.221, 0.347)
            self.m.fut(p, p + h * Y, 0.043, 0.043, MIEL, BOIS, 9)
            ton = self.r.choice(TISSUS)
            for y in (0.0, h - 0.038):
                self.m.fut(p + Y * y, p + Y * (y + 0.037), 0.127, 0.127, CHENE, BOIS, 14)
            for k in range(6):
                q = p + Y * (0.038 + (h - 0.076) * k / 6)
                self.m.fut(
                    q, q + Y * ((h - 0.076) / 6), 0.109, 0.095, melange(ton, 1.0 + k % 2 * 0.24), ÉTOFFE, 12
                )

    def plante(self, h=0.0):
        self.pot(0, h, 0, 0.557, INDIGO, "pichet")
        for i in range(17):
            a = i * tau / 6.18
            u, _, v = rotation(a)
            p = self.p(0, h + 0.547, 0)
            q = p + self.r.uniform(0.137, 0.442) * u + Y * self.r.uniform(0.162, 0.592)
            self.m.poutre(p, q, 0.016, "547742", BOIS)
            c = "83ac55" if i % 2 else "519056"
            for j in range(2):
                k = p.lerp(q, 0.32 + 0.31 * j)
                for s in (-1, 1):
                    t = k + v * s * 0.174 + Y * 0.135
                    milieu = k.lerp(t, 0.5) + Y * 0.042
                    for signe in (-1, 1):
                        self.m.face([k, milieu + u * signe * 0.079, t, milieu], c)
            if i % 4 == 0:
                for j in range(5):
                    self.m.boule(
                        q + 0.056 * (u * sin(j * tau / 5) + v * cos(j * tau / 5)),
                        (0.051, 0.064, 0.046),
                        "f1aa78",
                        ÉTOFFE,
                    )
                self.m.boule(q + Y * 0.042, (0.039, 0.051, 0.037), OR)
        if h == 0:
            self.appui((0, 0.303, 0), (0.43, 0.606, 0.43))


def tisserand(l):
    Poste(l, l.a - 0.276, -1.284, True, pi / 2).fresque(2.162, 1.403)
    Poste(l, -4.561, 1.01, angle=0.076).metier()
    Poste(l, -7.109, 0.074, angle=-pi / 2).bibliotheque(2.993, "linge")
    Poste(l, -4.559, 3.349, angle=pi).laine(2.263)
    Poste(l, -6.873, 3.156).plante()
    Poste(l, 4.32, 1.05, angle=0.097).repas(2.395)
    Poste(l, 7.034, 1.392, angle=pi / 2).bibliotheque(1.829, "vaisselle")
    Poste(l, 5.791, -1.207, angle=-0.08).coffre()
    Poste(l, 3.861, -3.501).laine(2.384)
    Poste(l, 6.531, -3.329).plante()
    Poste(l, -5.911, 2.489, True).lit(ROUGE, 1.671)
    Poste(l, -3.892, 3.304, True, pi).coffre(1.78)
    Poste(l, -4.991, 0.34, True).tapis(3.416, 1.655, INDIGO)
    Poste(l, -6.923, -2.496, True, -pi / 2).bibliotheque(2.631, "linge")
    Poste(l, -1.06, 2.711, True, -0.22).siege(0, 0, 1.083, VERT)
    Poste(l, 1.316, 3.089, True).plante()
    Poste(l, 3.337, 0.784, True).tapis(3.195, 2.883, l.ton)
    Poste(l, 4.057, 2.531, True, pi).ecritoire()
    Poste(l, 4.195, 1.512, True, pi).siege(0, 0, 0.538, INDIGO)
    Poste(l, 7.03, 1.016, True, pi / 2).bibliotheque(3.846, "linge")
    Poste(l, 6.431, -2.973, True, -0.3).coffre(1.318)


def boutique(l):
    Poste(l, 1.138, -l.b + 2.203).fresque(1.428, 0.912, 2)
    Poste(l, 5.966, -0.972, True, pi / 2).tonneau(0.926)
    Poste(l, 5.582, -1.93, True).tonneau(0.822)
    # Le guide est à gauche en entrant, avec une pile à emporter et un exemplaire déplié.
    Poste(l, -3.346, 1.39, angle=-0.177).ecritoire(True)
    Poste(l, -5.983, 0.68, angle=-pi / 2).bibliotheque(2.667, "livres")
    Poste(l, -4.056, 3.313, angle=pi).coffre(1.776)
    Poste(l, -5.666, 3.053).plante()
    Poste(l, -4.728, -1.431).bibliotheque(2.317, "fioles")
    Poste(l, 5.99, 1.447, angle=pi / 2).bibliotheque(3.659, "fioles")
    comptoir = Poste(l, 3.451, 1.191)
    comptoir.table(2.884, 0.826, 1.066, True)
    for i in range(6):
        comptoir.pot(
            0.514 + 0.288 * (i % 3), 1.066, -0.173 + i // 3 * 0.296, 0.317 - i // 3 * 0.087, VERNIS[i]
        )
    comptoir.livre(-0.334, 1.068, -0.052, ROUGE)
    comptoir.pot(-0.859, 1.066, 0.129, 0.267, ROUGE, "pichet")
    comptoir.bougie(-1.184, 1.066, -0.162)
    Poste(l, 5.46, -2.967, angle=pi / 2).coffre()
    Poste(l, -4.812, -3.481, True).bibliotheque(2.294, "reserve")
    Poste(l, -6.119, -0.682, True, -pi / 2).bibliotheque(2.318, "fioles")
    Poste(l, -3.815, -0.963, True).coffre(1.434)
    Poste(l, -5.949, 2.323, True, -pi / 2).bibliotheque(2.527, "livres")
    Poste(l, -2.964, 2.694, True, pi).ecritoire()
    Poste(l, -3.001, 1.608, True, pi).siege(0, 0, 0.562, ROUGE)
    Poste(l, -2.816, 1.776, True).tapis(3.57, 3.041, INDIGO)
    Poste(l, 0, 3.116, True).plante()
    Poste(l, 5.981, 1.862, True, pi / 2).bibliotheque(3.141, "reserve")
    Poste(l, 3.416, 2.568, True).lit(VERT, 1.204)
    Poste(l, 3.712, 0.671, True).coffre(1.559)


def chambres(l):
    m = Poste(l, 0, 0, True)
    h = l.e - l.etage
    for s, ton in [(-1, INDIGO), (1, ROUGE)]:
        # Deux chambres éclairées en façade, séparées par un salon donnant sur la baie d'axe.
        a = l.a - 0.18
        m.bois((2.196 * s, h / 2, 2.766), (0.155, h, 4.81), "f3d9b3", CHAUX)
        m.appui((2.196 * s, h / 2, 2.766), (0.192, h, 4.81))
        for t in (0.573, 2.718, 4.981):
            m.bois((2.196 * s, h / 2, t), (0.204, h, 0.201), CHENE, BOIS, 1)
        for x0, x1 in ((2.163, 4.762), (6.289, a)):
            x = s * (x0 + x1) / 2
            m.bois((x, h / 2, 0.424), (x1 - x0, h, 0.166), "f3d9b3", CHAUX)
            m.appui((x, h / 2, 0.424), (x1 - x0, h, 0.203))
            for y in (0.182, 1.096):
                m.bois((x, y, 0.424), (x1 - x0, 0.145, 0.21), NOYER, GRAVURE, 0)
        for x in (4.726, 6.326):
            m.bois((s * x, h / 2, 0.424), (0.148, h, 0.284), NOYER, BOIS, 1)
        m.bois((s * 5.525, (h + 2.251) / 2, 0.424), (1.524, h - 2.251, 0.175), "f3d9b3", CHAUX)
        m.bois((s * 5.525, 2.308, 0.424), (1.932, 0.181, 0.304), CHENE, GRAVURE, 0)
        m.bois((s * 5.525, 2.38, 0.237), (0.459, 0.289, 0.042), ton, BOIS, 2)
        for k in [-0.051, 0.051] if s > 0 else [0.0]:
            m.bois((s * 5.525 + k, 2.383, 0.21), (0.039, 0.17, 0.027), OR, LAITON)
        Poste(l, 3.685 * s, 3.684, True).lit(ton, 1.476)
        Poste(l, 3.587 * s, 1.367, True).coffre(1.525)
        Poste(l, 5.497 * s, 2.841, True).tapis(1.757, 3.441, ton)
        if s > 0:
            Poste(l, 7.289, 3.749, True).lit(ton, 1.346)
            Poste(l, 7.568, 1.337, True).plante()
        else:
            Poste(l, -7.473, 3.333, True, -pi / 2).ecritoire()
            Poste(l, -6.309, 3.379, True, -pi / 2).siege(0, 0, 0.56, ton)
            Poste(l, -7.518, 1.391, True).plante()
        Poste(l, 1.284 * s, 3.214, True, s * 1.168).siege(0, 0, 0.743, l.ton)
        Poste(l, 7.983 * s, -1.688, True, pi / 2 * s).bibliotheque(2.693, "linge")
    Poste(l, 0, 1.438, True).tapis(3.332, 2.079, "c67a43")
    for s in (-1, 1):
        Poste(l, 3.456 * s, 0.278, True, pi).fresque(1.613, 1.622, 1 if s < 0 else 4)
        Poste(l, 7.357 * s, 0.268, True, pi).fresque(1.24, 1.826, 3 if s < 0 else 2)
    salon = Poste(l, 0, 3.215, True)
    salon.table(0.991, 0.872, 0.668)
    salon.livre(0, 0.669, 0.031, VERT, True)


def auberge(l):
    Poste(l, 1.706, -l.b + 2.188).cles()
    Poste(l, -5.164, 1.545).suspension_ronde()
    Poste(l, -5.164, 1.545).repas(3.417)
    Poste(l, -7.818, -0.766, angle=-pi / 2).bibliotheque(3.711, "vaisselle")
    Poste(l, -6.495, 4.116, angle=pi).coffre(1.921)
    Poste(l, -3.074, 4.129).plante()
    accueil = Poste(l, 4.824, 2.573, angle=0.09)
    accueil.table(3.745, 0.974, 1.039, True)
    accueil.livre(-0.56, 1.041, 0.071, INDIGO, True)
    accueil.bougie(-1.359, 1.039, -0.08, 0.339)
    accueil.pot(1.146, 1.039, 0.009, 0.383, VERT, "pichet")
    for x in (0.605, 0.873, 1.495):
        accueil.pot(x, 1.039, 0.107, 0.194, CLAIR, "gobelet")
    Poste(l, 6.203, -0.54, angle=0.18).repas(2.496)
    Poste(l, 4.505, -4.496).bibliotheque(2.379, "vaisselle")
    Poste(l, 6.72, -4.13).tonneau(1.137)
    Poste(l, 7.793, -3.613).tonneau(0.934)
    Poste(l, 6.443, -3.094).tonneau(0.827)
    Poste(l, -6.711, -4.233).tonneau(0.943)
    Poste(l, 7.848, 3.886).plante()
    chambres(l)


def amenager(logis):
    # Les conduits rejoignent la souche du toit d'origine. Le foyer laisse
    # passer le visiteur des deux côtés et libère la première marche à gauche.
    # Un dévoiement dans les combles distingue l'axe du conduit et la souche.
    x = logis.plan["cheminee"] * {"maison-est": 4.561, "objets-h": 4.376, "auberge-h": 5.318}[logis.id]
    z = -logis.plan["plan"][3] * 0.184 + 0.538
    chauffage = Poste(logis, x, z)
    if logis.id == "objets-h":
        chauffage.poele()
    else:
        chauffage.foyer()
    for x in (-logis.a * 0.52, logis.a * 0.52):
        if not (logis.id == "auberge-h" and x < 0):
            Poste(logis, x, 1.14).suspension(logis.etage - 1.11, logis.etage - 0.58)
        Poste(logis, x, 1.96, True).suspension(logis.e - logis.etage - 0.791, logis.e - logis.etage - 0.146)
    if logis.id == "auberge-h":
        Poste(logis, 0.0, 1.119).tapis(2.46, 4.981, "8c4434")
        Poste(logis, 0.0, -1.391, True).suspension(2.451, logis.e - logis.etage - 0.161)
    elif logis.id == "objets-h":
        Poste(logis, 0.0, 0.661, angle=pi / 4).tapis(2.474, 2.474, logis.ton)
    else:
        Poste(logis, 0.0, 0.674).tapis(3.432, 3.257, logis.ton)
    {"maison-est": tisserand, "objets-h": boutique, "auberge-h": auberge}[logis.id](logis)
