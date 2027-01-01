"""Coordonnées communes aux quatre haltes et à leur contrôle, X est, Z sud."""

from math import atan2, cos, sin, dist
from lexio_ville_plan import Parcelle

NOMS = ("source", "pentes", "col", "belvedere")
LIEUX = ((520.0, -4040.0), (2950.0, -2110.0), (-880.0, -3840.0), (-3370.0, 2010.0))
ROUTES = (5, 4, 6, 2)
RAYONS = (120.0, 126.0, 104.0, 102.0)
NIVEAUX = (2.35, 20.0, 16.98, 19.05)
VASQUES = (2.494, 3.737, 5.132)


def point(q, h, a, r=0.0, d=0.0):
    return q[0] + r * cos(a) - d * sin(a), h, q[1] + r * sin(a) + d * cos(a)


def maisons(sol):
    v = sol.plan["stations"]
    for i, nom in enumerate(NOMS):
        if v[32 + i][4] != nom or v[32 + i][1:3] != list(LIEUX[i]):
            raise ValueError(f"{nom} déplacé")
    return [Parcelle(*q) for q in sol.plan["batiments"] if dist(q[1:3], LIEUX[1]) < 127.0]


def ouvrages(sol):
    """Chaque entrée rend le seuil pris au sol, la fin de pente et le centre du palier."""
    voies = sol.plan["voies"]
    x, z = voies[5][-1]
    a = atan2(z + 4040.0, x - 520.0)
    yield 32, a, (x, sol.hauteur(x, z) + 0.023, z), point(LIEUX[0], 2.35, a, 5.68), point(LIEUX[0], 2.35, a)
    i, j = voies[6][-2]
    col = LIEUX[2]
    a = atan2(j - col[1], i - col[0])
    x, _, z = point(col, 0.0, a, -4.8)
    yield (
        34,
        a,
        (x, sol.hauteur(x, z) + 0.024, z),
        point(col, 16.98, a, -16.86),
        point(col, 16.98, a, -22.4),
    )
    moulin = LIEUX[3]
    x, z = min(voies[2], key=lambda q: dist(q, moulin))
    a = atan2(z - moulin[1], x - moulin[0])
    x, _, z = point(moulin, 0.0, a, dist((x, z), moulin) - 4.62)
    yield 35, a, (x, sol.hauteur(x, z) + 0.024, z), point(moulin, 19.05, a, 6.83), point(moulin, 19.05, a)


def rues(sol, carte):
    for i, numero in enumerate(ROUTES):
        axe = [p for p in sol.plan["voies"][numero] if dist(p, LIEUX[i]) < RAYONS[i]]
        yield "voie" + str(numero), axe, sol.plan["largeurs"][numero]
    for i in range(67, 72):
        yield "rue" + str(i), sol.plan["annexes"][i], carte["rues"][i]["largeur"]
