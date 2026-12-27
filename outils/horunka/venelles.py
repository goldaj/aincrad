"""Portiques, galeries et cours. Les débords et les usages précis restent des choix de scène."""

from math import sin, cos, tau, pi
from random import Random

from maillage import (
    V,
    X,
    Y,
    Z,
    Lot,
    BOIS,
    GRAVURE,
    FER,
    LAITON,
    GRÈS,
    ÉMAIL,
    ÉTOFFE,
    TUILE,
    ARDOISE,
    melange,
    rotation,
)
from maisons import FONTE, CHENE, NOYER, CHEVRON, OR, BOIS_BLOND, lampe, PALETTE, jardiniere
from ornements import garde_corps, grappe, cep
from recolte import Etal
from ferronnerie import anneau
from toits import versant, faitage

BLANC_CHAUD = "ffefcf"
PIERRE = "d1ad8d"
SANGLE = "784334"


def rivet(m, o, face, r=0.024, ton=OR):
    m.fut(o - face * 0.003, o + face * 0.012, r, r * 0.79, ton, LAITON, 8)


def pied(m, p, h, c, couvert=True):
    """Le socle est dans le sol. Les poutres laissent l'axe du passage libre."""
    m.taille_douce(p + 0.19 * Y, (0.39, 0.534, 0.38), PIERRE, GRÈS, coupe=0.054)
    m.taille_douce(p + 0.458 * Y, (0.423, 0.09, 0.414), "f1d5b1", GRÈS, coupe=0.048)
    m.taille_douce(p + Y * (0.174 + h * 0.5), (0.213, h - 0.36, 0.208), CHENE, GRAVURE, coupe=0.022)
    for y, a, d, t, mt in [
        (0.537, 0.292, 0.11, NOYER, GRAVURE),
        (0.685, 0.243, 0.069, FONTE, FER),
        (h - 0.524, 0.24, 0.062, c, GRAVURE),
        (h - 0.401, 0.283, 0.091, NOYER, GRAVURE),
        (h - 0.293, 0.243, 0.104, c, GRAVURE),
        (h - 0.203, 0.312, 0.093, CHENE, GRAVURE),
        (h - 0.149, 0.337, 0.038, OR, LAITON),
        (h - 0.097, 0.362, 0.084, NOYER, GRAVURE),
    ]:
        m.taille_douce(p + y * Y, (a, d, a), t, mt, coupe=0.027)
    if couvert:
        for i in range(4):
            u = rotation(i * pi / 2)[0]
            m.taille_douce(
                p + u * 0.094 + Y * (h * 0.5 + 0.112),
                (0.045, h - 1.383, 0.094),
                c,
                GRAVURE,
                (u, Y, u.cross(Y)),
                1,
                0.007,
            )
            rivet(m, p + u * 0.121 + Y * 0.685, u, 0.019)
    m.obstacle(p + Y * h * 0.5, (0.359, h, 0.363), etiquette=m.nom + "-pilier")


class Rue:
    def __init__(self, plan, mat, depot):
        x, z, w, d, a = plan["plan"]
        self.nom = plan["id"]
        self.p = plan
        self.f = plan["facade"]
        self.a = w * 0.5 - 0.62
        self.b = d * 0.5 - plan.get("retrait", 0.68)
        self.h = plan["egout"]
        self.mat = mat
        self.rng = Random("rue-" + self.nom)
        self.m = Lot("Porche_" + self.nom, (x, plan["sol"], z), a, "Venelles")
        self.v = Lot("Fleurs_Cour_" + self.nom, self.m.centre, a, "Venelles")
        self.etal = Etal(self.m, depot)
        self.toit, self.base, self.rive = PALETTE[plan["toit"]]
        self.depot = depot

    def conclure(self):
        self.m.finir(self.mat)
        self.v.finir(self.mat)

    def rang(self, sommet, bas, largeur, axe):
        m = self.m
        t = self.toit if self.toit in (TUILE, ARDOISE) else TUILE
        proto = "Ecaille" if t == ARDOISE else "Losange"
        lot = self.etal.lot(proto, "toit")
        pente = bas - sommet
        v = pente.normalized()
        n = v.cross(axe).normalized()
        assert n.y > 0.0
        m.taille_douce(
            (sommet + bas) * 0.5 - n * 0.069,
            (largeur, 0.124, pente.length),
            NOYER,
            GRAVURE,
            (axe, n, v),
            0,
            0.017,
        )
        a, b = axe * (largeur * 0.5), v * pente.length
        m.face(
            [sommet + a, sommet - a, sommet - a + b, sommet + a + b],
            self.base,
            t,
            [(largeur / 2.9, 0), (0, 0), (0, pente.length / 2.45), (largeur / 2.9, pente.length / 2.45)],
        )
        versant(lot, None, sommet, bas, axe, largeur * 0.5, largeur * 0.5, t, self.base, self.rng, 0.158)
        m.poutre(bas - a - Y * 0.063, bas + a - Y * 0.063, 0.146, self.rive)
        m.poutre(
            bas - a - Y * 0.034 + v * 0.083, bas + a - Y * 0.034 + v * 0.083, 0.028, BOIS_BLOND, GRAVURE
        )
        for k in (-1, 1):
            m.poutre(sommet + k * a, bas + 0.147 * v + k * a, 0.121, NOYER, GRAVURE)

    def entree(self, portee, prof, hauteur, c, lilas=False):
        f = self.f
        m, v = self.m, self.v
        rng = self.rng
        n = Z * f
        p = self.b * n
        # Le petit toit passe sous l'appui de l'étage. La forme brisée distingue les portes.
        ferme = p + n * prof + hauteur * Y
        for sign in (-1, 1):
            a = p + sign * portee * X + n * (prof - 0.141)
            pied(m, a, hauteur, c)
            m.poutre(
                a + (hauteur - 0.954) * Y,
                a + (hauteur - 0.06) * Y - n * (prof - 0.208),
                0.165,
                NOYER,
                GRAVURE,
            )
            m.poutre(
                a + (hauteur - 0.027) * Y - n * prof,
                a + (hauteur - 0.027) * Y + n * 0.409,
                0.213,
                CHEVRON,
                GRAVURE,
            )
            m.poutre(a + Y * 0.118 - n * 0.074, a + Y * 0.118 - n * (prof - 0.197), 0.122, "ab8167", GRÈS)
            q = ferme + X * sign * portee - n * 0.141
            pts = [
                q - X * sign * 0.932 * (1.0 - cos(i * pi / 20)) - Y * 0.711 * (1.0 - sin(i * pi / 20))
                for i in range(11)
            ]
            m.courbe(pts, [0.094 - 0.039 * sin(pi * i / 10) for i in range(11)], c, GRAVURE, 8)
            m.poutre(q - X * 0.564 * sign, q - Y * 0.484, 0.048, CHENE, GRAVURE)
            rivet(m, q + n * 0.116, n, 0.047)
            if lilas and sign == -1:
                cep(m, v, a + 0.081 * n, f, hauteur - 0.052, rng, True)
            else:
                grappe(v, q + 0.117 * n, X, n, rng, 0.837, False)
        m.taille_douce(ferme - n * 0.151, (portee * 2 + 0.653, 0.219, 0.254), NOYER, GRAVURE, k=0)
        m.taille_douce(ferme - n * 0.013, (portee * 2 + 0.502, 0.101, 0.064), c, GRAVURE, k=0, coupe=0.011)
        for i in range(-4, 5):
            rivet(m, ferme + n * 0.021 + X * (portee * i / 5.0), n, 0.02)
        pignon = 0.966 if self.h < 5 else 0.554
        d = prof + 0.249
        x = portee + 0.433
        haut = p + n * d * 0.5 + Y * (hauteur + pignon + 0.211)
        for s in (-1, 1):
            bas = p + n * d * 0.5 + Y * (hauteur + 0.149) + X * s * x
            self.rang(haut, bas, d, -s * Z)
            m.poutre(
                ferme + X * s * (x + 0.021) + n * 0.253 + Y * 0.056,
                ferme + n * 0.253 + Y * (pignon + 0.114),
                0.169,
                c,
                GRAVURE,
            )
            m.poutre(
                ferme + X * s * (x - 0.181) + n * 0.263 + Y * 0.11,
                ferme + n * 0.263 + Y * (pignon - 0.034),
                0.043,
                BOIS_BLOND,
                GRAVURE,
            )
        crete = self.etal.lot("Faitiere", "crete")
        faitage(crete, haut - n * (d / 2), haut + n * (d / 2 + 0.191), Y, 0.13, self.rive, rng)
        m.poutre(haut + n * d * 0.5 - Y * 0.227, haut - n * d * 0.5 - Y * 0.227, 0.141, NOYER, GRAVURE)
        centre = ferme + Y * (pignon * 0.44 + 0.061) + n * 0.126
        m.fut(centre - n * 0.074, centre + n * 0.056, 0.216, 0.213, c, GRAVURE, 16)
        anneau(m, centre + 0.058 * n, X, Y, 0.193, 0.018, OR, n=22)
        for i in range(7):
            theta = tau * i / 7
            a = X * cos(theta) + Y * sin(theta)
            m.fut(
                centre + a * 0.044 + n * 0.07,
                centre + a * 0.144 + n * 0.076,
                0.024,
                0.046,
                BLANC_CHAUD,
                ÉMAIL,
                10,
            )
        m.boule(centre + 0.086 * n, (0.053, 0.053, 0.051), OR, LAITON, 12, 8)
        m.poutre(ferme - Y * 0.079, centre, 0.119, c, GRAVURE)
        if prof > 1.82:
            lampe(m, p + n * 0.931 + (hauteur - 0.487) * Y, 0.872)
            m.fut(p + n * 0.931 + Y * (hauteur - 0.19), haut, 0.024, 0.024, FONTE, FER, 8)

    def balcon(self, f, x, demi, prof, c, plantes):
        m, v = self.m, self.v
        rng = self.rng
        n = Z * f
        sol = self.h * 0.51 + 0.087
        p = X * x + n * self.b + Y * sol
        m.taille_douce(
            p + n * (prof * 0.5) - Y * 0.067, (2 * demi + 0.261, 0.129, prof + 0.07), CHEVRON, GRAVURE, k=0
        )
        for i in range(7):
            q = p + prof * n * (i + 0.5) / 7
            m.taille_douce(
                q + Y * 0.017,
                (2 * demi + 0.211, 0.064, prof / 7 - 0.009),
                melange(CHENE, rng.uniform(0.835, 1.116)),
                GRAVURE,
                k=0,
                coupe=0.012,
            )
        for i in (-1, 0, 1):
            q = p + X * (demi - 0.103) * i
            m.poutre(q - Y * 0.173, q + n * (prof + 0.238) - 0.174 * Y, 0.177, NOYER, GRAVURE)
            if i:
                m.poutre(q - Y * 0.878 + n * 0.092, q + n * (prof - 0.072) - Y * 0.186, 0.141, c, GRAVURE)
            rivet(m, q - 0.173 * Y + n * (prof + 0.331), n, 0.043)
        m.taille_douce(
            p + n * (prof + 0.074) - Y * 0.049, (demi * 2 + 0.326, 0.207, 0.142), c, GRAVURE, k=0
        )
        garde_corps(m, p + Y * 0.046 + n * prof, f, demi * 2, 0.924, 0.045, True)
        for i in (-1, 1):
            q = p + i * demi * X
            for y in (0.16, 0.923):
                m.poutre(q + Y * y, q + Y * y + n * prof, 0.086, NOYER)
            for k in range(5):
                o = q + n * prof * (k + 0.5) / 5
                m.poutre(o + Y * 0.177, o + Y * 0.926, 0.04, c, GRAVURE)
            if plantes:
                jardiniere(m, v, q + Y * 0.898 + n * (prof + 0.217) - i * 0.691 * X, f, rng)
                grappe(v, q - i * 0.199 * X + Y * 0.847 + n * (prof + 0.357), X, n, rng, 0.741, i < 0)

    def corde(self, f, x, demi, prof, h, style=0):
        m = self.m
        rng = self.rng
        n = Z * f
        u = X * f
        p = X * x + n * (self.b + prof)
        pente = 0.084 if style == 1 else -0.172

        def fil(t):
            return (
                p
                + u * demi * (t * 2 - 1)
                + (h + pente * t - 0.294 * sin(t * pi)) * Y
                + n * (0.119 * sin(t * pi))
            )

        c = [fil(i / 48) for i in range(49)]
        m.courbe(c, 0.0115, "b19663", GRAVURE, 6)
        for t in (0, 1):
            q = fil(t)
            if style == 2:
                m.poutre(q - n * prof, q + n * 0.119, 0.093, NOYER)
                m.poutre(q - n * prof - Y * 0.661, q - n * 0.132, 0.083, CHENE)
            else:
                o = q - Y * q.y
                m.fut(o - 0.116 * Y, q + 0.211 * Y, 0.079, 0.053, CHENE, BOIS, 10)
                m.fut(o - 0.11 * Y, o + 0.19 * Y, 0.135, 0.119, "aa8f78", GRÈS, 9)
                m.fut(q + 0.091 * Y, q + 0.172 * Y, 0.065, 0.067, FONTE, FER)
                m.boule(q + 0.208 * Y, (0.079, 0.103, 0.079), BOIS_BLOND, GRAVURE, 10, 5)
                m.obstacle(o + 1.23 * Y, (0.102, 2.52), etiquette="Séchoir")
            for j in range(3):
                anneau(
                    m,
                    q + Y * (0.013 - j * 0.021),
                    X,
                    Z,
                    0.051 if style != 2 else 0.069,
                    0.012,
                    "b18355",
                    BOIS,
                    n=11,
                )
        # Chaque pièce garde un ourlet foncé et deux attaches au câble. Le vent n'agit qu'en bas.
        jeux = [
            [
                (0.83, 1.08, "c7e2db", "256675"),
                (1.38, 1.43, "ffedc9", "ae5a4a"),
                (0.581, 0.85, "8b9785", "f3cd93"),
                (0.55, 0.78, "e7ba8a", "8d4827"),
                (0.99, 1.16, "f6ebd0", "b0533e"),
            ],
            [
                (0.727, 1.02, "8b4635", "f6db86"),
                (0.86, 1.38, "588688", "d4c593"),
                (1.11, 1.07, "eeb668", "a6442e"),
                (0.615, 1.06, "fff4d8", "bd8d43"),
            ],
            [
                (1.46, 1.84, "f4e4cb", "529897"),
                (1.05, 1.38, "efe7e4", "7c96a4"),
                (0.64, 1.03, "5a8478", "d8c592"),
                (1.43, 1.58, "fff5d8", "317870"),
            ],
        ]
        pieces = jeux[style]
        marge = (2 * demi - sum(w for w, h, c, o in pieces)) / (len(pieces) + 1)
        assert marge > 0
        start = marge
        for index, (w, haut, teinte, ourlet) in enumerate(pieces):
            phase = rng.random() * tau
            f0 = start / (demi * 2)
            f1 = f0 + w / (demi * 2)
            cote = rng.uniform(-0.17, 0.142)
            plis = rng.choice([2.31, 2.88, 3.55])

            def point(a, t):
                centre = fil(f0 + (f1 - f0) * a)
                ondulation = 0.034 * sin(tau * a * plis + phase - t * 0.427) + 0.017 * sin(
                    tau * a * 5.7 + t * 0.932
                )
                s = 0.09 * sin(t * pi * 0.971) * cos(a * pi) + 0.077 * t * t
                return (
                    centre
                    - Y
                    * (
                        t * haut
                        - 0.019 * sin(pi * t)
                        + 0.06 * t * (a - 0.5)
                        + 0.013 * sin(a * tau * 2.8) * t
                    )
                    + n * (0.003 + ondulation * min(1, t * 5) + s)
                    + u * (t * cote + ondulation * 0.276 * t)
                )

            for x0 in [0.065, 0.934]:
                ep = fil(f0 * (1.0 - x0) + x0 * f1)
                m.taille_douce(ep, (0.031, 0.126, 0.041), BOIS_BLOND, GRAVURE, coupe=0.008)
                m.fut(ep + 0.016 * n, ep + 0.026 * n, 0.009, 0.009, OR, LAITON, 7)
            axes = [0, 0.028] + [i / 18 for i in range(1, 18)] + [0.972, 1.0]
            niveaux = [0, 0.028, 0.112, 0.23, 0.392, 0.55, 0.708, 0.824, 0.883, 0.902, 0.93, 0.97, 1.0]
            for j in range(len(niveaux) - 1):
                for i in range(len(axes) - 1):
                    bord = i in (0, len(axes) - 2) or j in (0, 8, 11)
                    ton = ourlet if bord or (j == 9 and index % 2) else teinte
                    coords = [
                        (axes[a], niveaux[b]) for a, b in [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]
                    ]
                    m.face(
                        [point(*p) for p in coords],
                        ton,
                        ÉTOFFE,
                        [(s * w, t * haut) for s, t in coords],
                        [(0.039 + haut * 0.061) * t * t for s, t in coords],
                    )
            start += w + marge

    def echelle(self, p, n, h, largeur=0.519):
        m = self.m
        # Le pied porte sur le chemin, la tête est calée contre la traverse haute.
        u = Y.cross(n).normalized()
        a = p + n * h * 0.268
        b = p + h * Y
        r = (b - a).normalized()
        g = u.cross(r)
        for j in (-1, 1):
            aa = a + u * (largeur + 0.061) * j * 0.5
            bb = b + u * (largeur - 0.021) * j * 0.5
            m.poutre(aa - 0.08 * Y, bb + 0.099 * r, 0.068, CHENE, GRAVURE)
            m.poutre(aa - 0.04 * Y, aa + 0.131 * r, 0.077, FONTE, FER)
            for t in (0.122, 0.823):
                q = aa.lerp(bb, t)
                m.poutre(q - r * 0.016, q + r * 0.024, 0.077, FONTE, FER)
                rivet(m, q + n * 0.032, g, 0.013)
        nombre = round(h / 0.279)
        for i in range(nombre):
            t = (i + 1) / (nombre + 1)
            q = a.lerp(b, t)
            m.fut(
                q - u * (largeur * 0.5 + 0.066),
                q + u * (largeur * 0.5 + 0.066),
                0.025,
                0.024,
                self.rng.choice([CHENE, BOIS_BLOND, "ca965c"]),
                GRAVURE,
                8,
            )
        m.obstacle(
            a.lerp(b, 0.35) + Y * h * 0.102,
            (largeur + 0.103, h * 0.89, h * 0.224)
            if abs(n.z) > 0.5
            else (h * 0.224, h * 0.89, largeur + 0.103),
            etiquette="Échelle",
        )


def cours(plans, mat, depot):
    from bucher import buches, reserve

    buches(mat)
    for plan in plans:
        r = Rue(plan, mat, depot)
        f, a, b = r.f, r.a, r.b
        if r.nom == "logement":
            r.entree(1.813, 1.889, 2.794, "833c32", True)
            r.balcon(-f, -3.017, 3.126, 1.349, "744134", True)
            r.corde(-f, 3.802, 3.35, 2.411, 2.707)
            r.etal.fut(X * (a - 0.911) + Z * (b + 1.092))
        elif r.nom == "maison-sud":
            r.balcon(f, 0.0, 4.18, 1.637, "526451", True)
            r.balcon(-f, 5.04, 3.207, 1.15, "845436", False)
            reserve(r, -f, -4.36, 3.006, 2.17, 2.999, True, True)
            r.corde(-f, 4.981, 3.156, 1.974, 3.043, 2)
        elif r.nom == "maison-ouest":
            r.entree(1.416, 1.449, 2.699, "2f8279", False)
            reserve(r, -f, 3.173, 1.831, 1.777, 3.141, False)
            r.etal.fut(V((-4.158, 0.006, -b - 0.99)), 1.039)
            r.etal.fut(V((-5.053, 0.006, -b - 0.841)), 0.829)
        elif r.nom == "maison-verger":
            r.entree(1.673, 2.261, 2.914, "729053", True)
            r.echelle(V((4.934, 0, b + 0.255)), Z, 3.824)
            r.etal.panier(V((3.963, 0.019, b + 1.236)))
            r.etal.fut(V((-a + 0.127, 0, b + 0.926)))
            r.etal.panier(V((-a + 0.127, 1.007, b + 0.926)), 0.88)
        elif r.nom == "maison-est":
            r.balcon(f, 3.953, 3.06, 1.036, "446582", True)
            r.corde(-f, -1.005, 3.184, 2.54, 2.48, 1)
            r.echelle(V((-a - 0.252, 0, -1.989)), -X, 5.366)
        elif r.nom == "armes-h":
            reserve(r, -f, 1.392, 2.17, 2.247, 3.382, True, True)
        elif r.nom == "auberge-h":
            r.balcon(-f, 1.159, 5.422, 1.712, "457164", True)
            r.corde(-f, 1.268, 3.396, 1.992, 3.615, 2)
            r.etal.fut(V((6.588, 0, -b - 1.602)), 1.038)
            r.etal.fut(V((7.271, 0, -b - 0.842)), 1.171)
            r.etal.fut(V((7.672, 0, -b - 1.827)), 1.048)
        elif r.nom == "objets-h":
            r.balcon(-f, 0.0, 3.16, 1.443, "3e706f", True)
            r.echelle(V((-4.41, 0, -b - 0.194)), -Z, 5.12)
        elif r.nom == "restaurant":
            reserve(r, -f, 5.875, 2.317, 1.832, 3.097)
            r.balcon(-f, -4.329, 3.724, 1.466, "7a4832", False)
        elif r.nom == "etable":
            r.echelle(V((a + 0.162, 0, 1.45)), X, 3.779)
        r.conclure()
