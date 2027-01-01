"""Répartir des haltes, une végétation et des formes d'érosion près d'une voie.

Mètres X, Z. Indépendant de Blender. Les bords de voie sont réservés comme
capsules et les lots comme disques. Pour une maison, réserver d'abord son
emprise puis prolonger ses traversées jusqu'au débouché.
"""
from collections import defaultdict
from itertools import pairwise
from math import floor, hypot


class Recul:
    def __init__(self, maille=40.):
        self.maille = maille
        self.cases = defaultdict(list)

    def grille(self, a, b, rayon):
        def pas(x, y):
            return range(floor((min(x, y)-rayon)/self.maille),
                         floor((max(x, y)+rayon)/self.maille)+1)
        for i in pas(a[0], b[0]):
            for j in pas(a[1], b[1]):
                yield i, j

    def reserver(self, x, z, rayon, fin=None):
        a = x, z
        b = fin or a
        u, v = b[0]-x, b[1]-z
        f = (x, z, u, v, 1./(u*u+v*v) if u or v else .0, rayon)
        for case in self.grille(a, b, rayon):
            self.cases[case].append(f)

    def voie(self, axe, largeur):
        for a, b in pairwise(axe):
            self.reserver(*a, largeur*.5, b)

    def libre(self, x, z, rayon, *, retenir=False):
        for case in self.grille((x, z), (x, z), rayon):
            for a, b, u, v, f, r in self.cases.get(case, ()):
                dx, dz = x-a, z-b
                t = max(0., min(1., (dx*u+dz*v)*f))
                if (dx-u*t)**2+(dz-v*t)**2 < (rayon+r)**2:
                    return False
        if retenir:
            self.reserver(x, z, rayon)
        return True


def jalons(axe, depart, rythme):
    """Chaînage progressif et tangente. Le pas peut varier d'un point à l'autre."""
    cumul = .0
    s = depart
    for (x, z), (x1, z1) in pairwise(axe):
        d = hypot(x1-x, z1-z)
        if d<1.e-6:
            continue
        tx, tz = (x1-x)/d, (z1-z)/d
        while s<cumul+d:
            yield s, x+tx*(s-cumul), z+tz*(s-cumul), tx, tz
            ajout = rythme(s)
            if ajout<=0.:
                raise ValueError(f"Pas de distribution non positif à {s:.2f} m")
            s += ajout
        cumul += d


def pistes(plan):
    acces = Recul()
    for i in (6, 18):
        acces.voie(plan["voies"][i], plan["largeurs"][i]+.41)
    largeurs = (3., 3., 3., 5., 3.6, 3.6, 3.6, 3.6, 3.6)
    for i, largeur in enumerate(largeurs):
        acces.voie(plan["annexes"][72+i], largeur+.193)
    # La route 6 commence à la bouche de la galerie 5.
    acces.reserver(*plan["voies"][6][0], 38.)
    acces.reserver(3360., 2720., 62.)
    return acces
