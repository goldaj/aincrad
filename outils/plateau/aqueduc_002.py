"""L’oued des terres sèches. Implantation du dessin 002-v1, sept piles et deux brèches.

Le centre de carte se trouve sur la piste, à 34 m de la pile du milieu.
Le fond, la pierre ocre, les voûtes et le lit du canal sont proposés pour le jeu.
"""

from math import cos, sin, pi
from random import Random

X0, Z0, Y0 = -3382.0, 4798.0, 3.46
ANGLE = 0.32
PILES = (-48, -36, -12, 0, 12, 36, 48)
ARCHES = (-42, -6, 6, 42)


def xz(u, v):
    return [
        round(X0 + u * cos(ANGLE) - v * sin(ANGLE), 4),
        round(Z0 + u * sin(ANGLE) + v * cos(ANGLE), 4),
    ]


def relief(est, sud, h, pistes):
    """Le lit nu monte doucement jusqu’aux deux rives, sans toucher aux voies."""
    import numpy as np

    i = slice(*est.searchsorted([X0 - 125, X0 + 125]))
    j = slice(*sud.searchsorted([Z0 - 142, Z0 + 142]))
    x, z = np.meshgrid(est[i] - X0, sud[j] - Z0)
    u = x * cos(ANGLE) + z * sin(ANGLE)
    v = -x * sin(ANGLE) + z * cos(ANGLE)

    def rampe(a):
        t = np.clip(a, 0.0, 1.0)
        return t * t * (3.0 - 2.0 * t)

    t = (
        rampe((80.0 - abs(u)) / 42.0)
        * rampe((91.0 - abs(v)) / 29.0)
        * rampe((pistes[j, i] - 6.0) / 9.0)
    )
    bord = rampe((abs(v) - 51.0 - 4.0 * np.sin(u * 0.165)) / 14.0)
    h[j, i] += (
        Y0 + bord * (1.3 + 0.44 * np.sin(u * 0.22) + 0.25 * np.cos(u * 0.65)) - h[j, i]
    ) * t


def chemin(q):
    """Appui dans le lit, sous la seconde grande arcade et au-delà."""
    p = [[-3350.0, 4810.0, Y0]]
    for u in range(32, -21, -2):
        x, z = xz(u, 6.0)
        p.append([x, z, round(q.mesure(x, z), 5)])
    return p


class Canal:
    def __init__(self, g):
        from maillage import rotation

        self.axes = rotation(ANGLE)
        self.g = g
        self.o = g.lot("PontDesSables", "Oued")
        self.r = Random(43500860)
        self.c = g.appuis

    def p(self, u, y, v):
        from maillage import V

        a, b, c = self.axes
        return V((X0, Y0, Z0)) + a * u + b * y + c * v

    def bloc(self, u, y, v, w, h, l, ton, contact=True):
        from maillage import ROC

        p = self.p(u, y, v)
        self.o.bloc(p, (w, h, l), ton, ROC, self.axes)
        if contact:
            self.c.bloc(p, (w, h, l), "ffffff", axes=self.axes)

    def pile(self, v):
        from maillage import melange

        # Bloc d’assise 6 × 8 m. La section décroît au-dessus du lit.
        self.bloc(0.0, -0.11, v, 6.0, 1.0, 8.0, "99664b")
        self.bloc(0.0, 0.61, v, 5.47, 0.45, 7.29, "b07950")
        self.bloc(0.0, 0.987, v, 5.08, 0.305, 6.53, "e2a568")
        self.bloc(0.0, 3.256, v, 4.677, 4.26, 5.854, "8a5141")
        for i in range(9):
            h = 1.374 + i * 0.472
            ton = melange(
                ("b77451", "b5724d", "c58757")[i % 3], self.r.uniform(0.91, 1.08)
            )
            for s in (-1, 1):
                n = 3 + i % 2
                for k in range(n):
                    d = 5.94 / n
                    self.bloc(
                        s * 2.347,
                        h,
                        v - 2.97 + (k + 0.5) * d,
                        0.139,
                        0.451,
                        d - 0.021,
                        melange(ton, self.r.uniform(0.89, 1.12)),
                        False,
                    )
                for k in range(3):
                    self.bloc(
                        (k - 1) * 1.547,
                        h,
                        v + s * 2.947,
                        1.527,
                        0.451,
                        0.119,
                        melange(ton, self.r.uniform(0.92, 1.16)),
                        False,
                    )
        self.bloc(0.0, 5.436, v, 4.96, 0.237, 6.08, "8d4c38")
        self.bloc(0.0, 5.658, v, 5.106, 0.215, 6.38, "dfae71")
        self.bloc(0.0, 5.835, v, 5.016, 0.153, 6.24, "f1c992")
        self.bloc(0.0, 7.74, v, 4.37, 3.664, 5.977, "be7851")
        self.canal(v, 6.0)
        # Marques de maçon au droit du chaînage, vers la piste.
        for s in (-1, 1):
            self.bloc(s * 2.475, 3.1, v, 0.15, 1.64, 0.927, "8b5443", False)
            for k in range(3):
                self.bloc(
                    s * 2.557,
                    2.77 + k * 0.334,
                    v,
                    0.082,
                    0.098,
                    0.471 - 0.077 * k,
                    "f7cc86",
                    False,
                )

    def canal(self, v, longueur):
        self.bloc(0.0, 9.656, v, 4.59, 0.205, longueur, "7e4335")
        self.bloc(0.0, 9.891, v, 4.813, 0.276, longueur, "ebb075")
        self.bloc(0.0, 10.063, v, 3.871, 0.087, longueur, "744639")
        for s in (-1, 1):
            self.bloc(s * 1.758, 10.529, v, 0.567, 1.051, longueur, "ad6b49")
            for k in (-2, -1, 0, 1, 2):
                self.bloc(
                    s * 1.758,
                    11.156,
                    v + k * longueur / 5.0,
                    0.66,
                    0.214,
                    longueur / 5.0 - 0.021,
                    self.r.choice(("d9ae77", "e2b574", "efc08b")),
                )

    def arche(self, v):
        from maillage import ROC, melange

        # Un voussoir par pas angulaire. La clef dépasse les deux parements.
        n = 17
        for i in range(n):
            a = pi * (i + 0.004) / n
            b = pi * (i + 0.996) / n
            cle = i == n // 2
            t = 2.65 if cle else 2.466 + 0.032 * sin(i * 7.82)
            rayon = 2.82 if cle else 3.0
            ton = melange("f3c586" if cle else "cb925f", self.r.uniform(0.84, 1.138))
            profils = []
            for x in (-t, t):
                profils.append(
                    [
                        self.p(x, 5.91 + r * sin(j), v + r * cos(j))
                        for j, r in ((a, rayon), (b, rayon), (b, 3.69), (a, 3.69))
                    ]
                )
            for o in (self.o, self.c):
                o.face(profils[0][::-1], ton, ROC)
                o.face(profils[1], ton, ROC)
                for k in range(4):
                    o.face(
                        [
                            profils[0][k],
                            profils[1][k],
                            profils[1][k - 1],
                            profils[0][k - 1],
                        ],
                        ton,
                        ROC,
                    )
        for k in range(16):
            z = -3.0 + (k + 0.5) * 0.375
            h = 5.91 + (3.506**2 - z * z) ** 0.5
            self.bloc(0.0, 0.5 * (h + 9.58), v + z, 4.35, 9.58 - h, 0.376, "984e37")
        self.canal(v, 6.0)

    def breche(self, v):
        from maillage import ROC, Y, rotation

        for s in (-1, 1):
            for i in range(3):
                self.bloc(
                    0.0,
                    7.612 + i * 0.887,
                    v + s * (8.61 - 0.428 * i),
                    4.319,
                    0.904,
                    0.869 + 0.78 * i,
                    "a95837",
                )
        for i in range(36):
            u = self.r.uniform(-7.0, 9.0)
            w = v + self.r.uniform(-5.0, 5.0)
            a = ANGLE + self.r.uniform(-1.3, 1.3)
            taille = self.r.uniform(0.36, 1.244)
            p = self.g.sol(*xz(u, w)) + Y * taille * 0.095
            dims = (taille * 1.57, taille * 0.466, taille * 0.822)
            self.o.bloc(
                p, dims, self.r.choice(("e6ab74", "d18b63", "9e5640")), ROC, rotation(a)
            )
            self.c.bloc(p, dims, "ffffff", axes=rotation(a))


def installer(g):
    a = Canal(g)
    for v in PILES:
        a.pile(v)
    for v in ARCHES:
        a.arche(v)
    for v in (-24, 24):
        a.breche(v)


def rides(est, sud, h, pistes):
    """Ondulations d’échelles distinctes, épaulements aux deux culées de l’oued."""
    import numpy as np

    i = slice(*est.searchsorted([-3940, -1825]))
    j = slice(*sud.searchsorted([800, 5315]))
    x, z = np.meshgrid(est[i], sud[j])
    r = h[j, i]

    def pente(a):
        t = np.clip(a, 0.0, 1.0)
        return t * t * (3.0 - 2.0 * t)

    masque = (
        pente((-x - 1860.0) / 151.0)
        * pente((z - 840.0) / 152.0)
        * pente((5280.0 - z) / 178.0)
    )
    masque *= pente((pistes[j, i] - 12.0) / 36.0)
    for a, b, d in (
        (-2610.0, 1590.0, 31.0),
        (-2737.0, 2175.0, 17.0),
        (-3110.0, 2780.0, 109.0),
        (-2340.0, 1140.0, 79.0),
        (-1920.0, 1820.0, 48.0),
        (-2050.0, 1040.0, 32.0),
    ):
        masque *= pente((np.hypot(x - a, z - b) - d) / 38.0)
    u = (x - X0) * cos(ANGLE) + (z - Z0) * sin(ANGLE)
    v = -(x - X0) * sin(ANGLE) + (z - Z0) * cos(ANGLE)
    berge = np.abs(v + 0.1 * u * np.sin(0.043 * u) + 0.05 * u) - 52.0
    masque *= pente((np.maximum(abs(u) - 62.0, berge)) / 22.0)
    dos = np.sin(0.0171 * x + 0.0124 * z + 0.79 * np.sin(0.0311 * z)) + 0.568 * np.sin(
        0.044 * z - 0.007 * x + 12.6
    )
    fines = 0.28 * np.sin(0.124 * x - 0.0682 * z + 2.0 * dos) + 0.073 * np.sin(
        0.276 * z + 0.074 * x + dos
    )
    # La strate nue garde des creux d’érosion autour des bancs de sable.
    detritus = pente((dos - 0.53) * 1.2)
    r += masque * (
        1.9
        + 2.18 * dos
        + fines
        + detritus * (4.41 + 4.2 * np.sin(0.0224 * x - 0.0083 * z))
    )
    r += (
        masque
        * (1.0 - pente((abs(u) - 7.0) / 75.0))
        * (1.0 - pente((berge - 32.0) / 57.0))
        * (5.6 + 1.6 * dos)
    )


def affleurements(g):
    from gres_ouest import _lame, _touffe
    from math import hypot

    o = g.lot("GresDunes", "Oued")
    r = Random(38527925)
    for sens in (-1, 1):
        for j in range(18):
            u = r.uniform(-43.0, 16.0)
            v = sens * r.uniform(59.0, 71.0)
            x, z = xz(u, v)
            if g.carte.mesure(x, z, g.carte.v) < 11.8:
                continue
            _lame(
                g,
                o,
                x,
                z,
                r.uniform(3.12, 8.52),
                r.uniform(2.42, 5.63),
                r.uniform(2.69, 6.17),
                ANGLE + 0.3 * cos(u),
                r,
            )
    # Quelques langues de grès affleurent dans l’axe de l’eau tarie.
    for a, b, w, d in (
        (-3382.0, 4798.0, 98.0, 19.0),
        (-2621.0, 1581.0, 91.0, 19.0),
        (-2737.0, 2175.0, 69.0, 11.0),
    ):
        for j in range(31):
            t = r.uniform(-3.14, 3.14)
            dist = r.uniform(d + 8.0, w)
            x = a + cos(t) * dist
            z = b + sin(t) * dist
            if a == X0 and (
                abs((x - a) * sin(ANGLE) - (z - b) * cos(ANGLE)) < 12.0
                or abs(x - a) < 29.0
            ):
                continue
            if g.carte.mesure(x, z, g.carte.v) < 9.42:
                continue
            if hypot(x - a, z - b) < d:
                continue
            k = r.uniform(0.32, 0.89) if dist < 0.6 * w else r.uniform(0.81, 2.4)
            if dist > 0.63 * w and g.carte.mesure(x, z, g.carte.v) > 12.5:
                _lame(g, o, x, z, 3.1 * k, 1.15 * k, 1.27 * k, 0.29 + 0.053 * j, r)
            for i in range(7):
                m = x + r.gauss(0.0, 1.81)
                n = z + r.gauss(0.0, 0.97)
                if g.carte.mesure(m, n, g.carte.v) < 3.15:
                    continue
                q = g.sol(m, n, -0.052)
                if i % 4 == 0:
                    _touffe(o, q, r)
                else:
                    g.poser(
                        "GresEclats1" if i % 2 else "GresEclats2",
                        q,
                        r.uniform(0.0, 6.28),
                        r.uniform(0.35, 1.42),
                    )
