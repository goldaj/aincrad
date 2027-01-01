"""Ancrages et alignements des clairières. Mètres du plateau, Y vertical."""

from math import dist, cos, sin, tau, sqrt
from random import Random

from stachion_relais_plan import Recul

CENTRES = {
    0: (-2568.0, 3624.0),
    3: (-1670.0, 4110.0),
    4: (-1480.0, 4230.0),
    5: (-1320.0, 4160.0),
    6: (-3760.0, 1770.0),
    7: (-4020.0, 828.0),
}
RAYONS = {i: 78.0 if i == 0 else 96.0 for i in CENTRES}
VOIES = {0: (0, 9), 3: (8,), 4: (8,), 5: (8,), 6: (9,), 7: (9,)}
ARRIVEE = (-2568.0, 12.0, 3624.0)
SORTIE = (0.6164982214, 0.0, 0.7873562999)
PORTE = tuple(t - 1.5 * d for t, d in zip(ARRIVEE, SORTIE))
RUINES = [
    (6.0, -1.0, -0.275, 2.77),
    (-9.0, -4.0, 0.27, 2.56),
    (-6.0, 9.0, -0.151, 2.88),
    (16.0, 12.0, 0.43, 2.39),
    (-17.0, -15.0, 0.264, 2.63),
]
# Plan local des détours. Le dernier point revient sur la voie ou donne un point de vue.
DETOURS = {
    0: [[(9.0, 11.0), (16.0, 8.0), (18.0, -3.0), (12.0, -12.0), (2.0, -17.0), (-10.0, -10.0)]],
    3: [[(-8.0, -6.0), (-10.0, 0.0), (-8.0, 8.0), (1.0, 11.0), (9.0, 7.0)]],
    4: [[(-4.0, -0.6), (-3.0, 3.5), (0.0, 4.6), (3.4, 3.8), (4.0, 0.0)]],
    5: [
        [
            (-10.0, 5.0),
            (-11.0, -4.0),
            (-6.0, -10.0),
            (3.0, -11.0),
            (10.0, -5.0),
            (11.0, 5.0),
            (5.0, 9.0),
            (0.0, 0.0),
        ],
        [(0.0, 0.0), (5.0, -3.0), (10.0, -5.0)],
    ],
    6: [
        [(0.0, 0.0), (10.0, -4.0), (20.0, -8.0), (30.0, -12.0), (38.0, -16.0)],
        [(30.0, -12.0), (23.0, -19.0), (11.0, -21.0), (-7.0, -20.0)],
    ],
    7: [
        [(0.0, 0.0), (6.0, -1.0), (11.0, 4.0), (16.0, 12.0), (6.0, 15.0), (4.0, 16.0)],
        [(0.0, 0.0), (-6.0, 9.0), (-11.0, 5.0), (-9.0, -4.0), (-17.0, -15.0), (-4.0, -16.0)],
    ],
}


def controle_plan(sol, carte=None):
    if any(tuple(sol.plan["stations"][k][1:3]) != q for k, q in CENTRES.items()):
        raise ValueError("Repères déplacés")
    for k, q in CENTRES.items():
        for i in VOIES[k]:
            if carte and list(q) not in carte["voies"][i]["points"]:
                raise ValueError(f"{k} absent de la voie {i}")
    a, b = sol.plan["voies"][0][:2]
    if (
        tuple(a) != CENTRES[0]
        or dist([(j - i) / dist(a, b) for i, j in zip(a, b)], SORTIE[::2]) > 1.0e-7
        or abs(sol.hauteur(*a) - 12.0) > 0.003
    ):
        raise ValueError("Raccord avec le septième à reprendre")


def rues(sol, k):
    """Tronçons entiers de chaussée qui touchent ou longent la réserve."""
    for i in VOIES[k]:
        v = sol.plan["voies"][i]
        pres = [j for j, q in enumerate(v) if dist(CENTRES[k], q) <= RAYONS[k] + 5.0]
        yield i, sol.plan["largeurs"][i], v[max(0, min(pres) - 1) : max(pres) + 2]


def detours(k):
    x, z = CENTRES[k]
    for ligne in DETOURS[k]:
        yield [(x + a, z + b) for a, b in ligne]


class Clairiere:
    """Réserver les axes et les gestes de composition avant de semer.

    Les coordonnées d'implantation restent locales. Les longueurs mesurent la
    taille réelle du modèle. Chaque couronne a sa propre graine et sa densité.
    """

    def __init__(self, sol, centre, rayon, voies, sentiers, graine):
        self.sol, self.x, self.z, self.R, self.graine = sol, *centre, rayon, graine
        self.cases = Recul(11.0)
        for _, largeur, points in voies:
            self.cases.voie(points, largeur + 1.6)
        for points in sentiers:
            self.cases.voie(points, 2.36)

    def pied(self, a, b):
        x, z = self.x + a, self.z + b
        return x, self.sol.hauteur(x, z), z

    def reserver(self, a, b, r):
        self.cases.reserver(self.x + a, self.z + b, r)

    def semer(self, suite, nombre, rayon, minimum, maximum, flux=lambda x, z: 1.0, echelle=(0.74, 1.27)):
        """Couronne uniforme en aire. La densité et les distances s'appliquent avant chaque pose."""
        rng = Random(self.graine + suite * 7687)
        restant = nombre
        for _ in range(nombre * 9):
            a, r = rng.random() * tau, sqrt(rng.uniform(minimum**2, maximum**2))
            x, z = cos(a) * r, sin(a) * r
            rotation, e = rng.uniform(-3.14, 3.14), rng.uniform(*echelle)
            place = rayon * e
            if r + place >= self.R - 0.5 or rng.random() >= flux(x, z):
                continue
            if self.cases.libre(self.x + x, self.z + z, place, retenir=True):
                yield self.pied(x, z), rotation, e
                restant -= 1
                if not restant:
                    break
