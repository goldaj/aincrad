"""Découper des repères 2D selon les triangles du sol, y compris au bord du plateau."""

import math

from .glb import HAUT, SOMMET


class Surface:
    def __init__(self, maille, pas):
        self.pas = pas
        self.cellules = {}
        pts = [s[:3] for s in SOMMET.iter_unpack(maille.sommets)]
        for k in range(0, len(maille.indices), 3):
            triangle = [pts[j] for j in maille.indices[k : k + 3]]
            # Un même triangle doit être visité une seule fois.
            x = min(p[0] for p in triangle)
            z = min(p[2] for p in triangle)
            cle = math.floor(x / pas), math.floor(z / pas)
            self.cellules.setdefault(cle, []).append(triangle)

    def voisins(self, x, z, r):
        def indices(v):
            return range(math.floor((v - r) / self.pas) - 1, math.floor((v + r) / self.pas) + 1)

        for i in indices(x):
            for j in indices(z):
                yield from self.cellules.get((i, j), ())

    def marquer(self, m, o):
        """Les repères ne créent pas de sol et ne créent pas de surface verticale."""
        x, y, z = m.position
        co, si = math.cos(m.angle), math.sin(m.angle)
        a, b = o["largeur"] / 2, o["profondeur"] / 2
        disque = o["forme"] == "disque"
        limite = (
            [(math.cos(j * math.tau / 20) * a, math.sin(j * math.tau / 20) * a) for j in range(20)]
            if disque
            else [(-a, -b), (a, -b), (a, b), (-a, b)]
        )
        couleur = "#307c60" if disque else "#bc6b45"

        def local(p):
            u, v = p[0] - x, p[2] - z
            return u * co + v * si, p[1] - y + 0.082, v * co - u * si

        for t in self.voisins(x, z, math.hypot(a, b)):
            poly = [local(p) for p in t]
            for i, bord in enumerate(limite):
                poly = couper(poly, limite[i - 1], bord)
                if len(poly) < 3:
                    break
            for i in range(2, len(poly)):
                u, v, w = poly[0], poly[i - 1], poly[i]
                aire = (v[0] - u[0]) * (w[2] - u[2]) - (v[2] - u[2]) * (w[0] - u[0])
                if abs(aire) > 1e-6:
                    m.facette([u, v, w], couleur, HAUT)


def couper(poly, a, b):
    """Intersection par demi-plan en XZ, hauteur interpolée sur l’arête."""

    def distance(p):
        return (b[0] - a[0]) * (p[2] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])

    sortie = []
    p = poly[-1]
    d = distance(p)
    for q in poly:
        e = distance(q)
        if (d >= 0) != (e >= 0):
            t = d / (d - e)
            sortie.append(tuple(x + (y - x) * t for x, y in zip(p, q)))
        if e >= 0:
            sortie.append(q)
        p, d = q, e
    return sortie
