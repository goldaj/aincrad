"""Le seuil de la tour et les deux contournements praticables de la gorge."""

from math import atan2, sin, pi
from passerelles_plan import Axe
from aiguilles_plan import BAS

ANGLE = atan2(BAS[1], BAS[0])
SOL = 11.0
SOMMET = 111.0
TRAVERSES = ((88.0, 182.0, 17.0), (485.0, 566.0, -22.0), (643.0, 744.0, -18.0))


def routes(sol):
    return {i: Axe((x, sol.hauteur(x, z), z) for x, z in sol.plan["voies"][i]) for i in (3, 16)}


def ecart(s, a, b, cote):
    return cote * sin(pi * (s - a) / (b - a)) ** 2 if a < s < b else 0.0


def traverses(sol, axe):
    for a, b, cote in TRAVERSES:
        points = []
        for i in range(91):
            s = a + (b - a) * i / 90.0
            x, _, z = axe.rive(s, ecart(s, a, b, cote), portee=6.0)
            points.append((x, sol.hauteur(x, z), z))
        yield Axe(points)


def prise(s, d, rayon):
    if abs(d) < rayon + 3.46:
        return True
    for a, b, cote in TRAVERSES:
        if s < a - rayon - 2.0 or s > b + rayon + 2.0:
            continue
        if any(
            abs(d - ecart(s + t, a, b, cote)) < rayon + 2.12
            for t in range(int(-rayon - 2.0), int(rayon + 3.0), 2)
        ):
            return True
    return False
