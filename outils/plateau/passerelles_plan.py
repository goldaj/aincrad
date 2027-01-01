"""Interroger un axe X,Y,Z à l'abscisse en plan, sans dépendance de rendu."""

from bisect import bisect_right
from itertools import accumulate, pairwise
from math import atan2, cos, dist, hypot, sin


class Axe:
    """Une section commune aux deux travées conserve le joint dans les virages."""

    def __init__(self, points):
        self.points = list(points)
        self.s = list(accumulate((dist(a[::2], b[::2]) for a, b in pairwise(self.points)), initial=0.0))
        self.fin = self.s[-1]
        if len(self.s) < 2 or any(u >= v for u, v in pairwise(self.s)):
            raise ValueError("Axe incomplet ou extrémités confondues")

    def position(self, s):
        j = max(0, min(len(self.s) - 2, bisect_right(self.s, s) - 1))
        a, b = self.points[j : j + 2]
        t = (s - self.s[j]) / (self.s[j + 1] - self.s[j])
        return tuple(v + (w - v) * t for v, w in zip(a, b))

    def angle(self, s, portee=0.21):
        a, b = self.position(s - portee), self.position(s + portee)
        return atan2(b[2] - a[2], b[0] - a[0])

    def rive(self, s, d=0.0, *, portee=0.21):
        x, y, z = self.position(s)
        a = self.angle(s, portee)
        return x - d * sin(a), y, z + d * cos(a)

    def decoupe(self, debut, fin, pas):
        """Conserver les sommets du tracé et espacer régulièrement les joints intermédiaires."""
        sommets = [debut] + [s for s in self.s if debut + 0.002 < s < fin - 0.002] + [fin]
        yield debut
        for a, b in pairwise(sommets):
            n = max(1, round((b - a) / pas))
            for i in range(1, n + 1):
                yield a + (b - a) * i / n


def rampe(trace, prolongement, profil, *, sol=0.0):
    """Le dernier sommet de la trace vaut 0. Le profil contient les couples (abscisse, Y)."""
    x, z = trace[-1]
    if isinstance(prolongement, (int, float)):
        i, j = trace[-2]
        k = prolongement / hypot(i - x, j - z)
        prolongement = [(x + k * (x - i), z + k * (z - j))]
    ligne = Axe((a, sol, b) for a, b in [*trace, *prolongement])
    origine = ligne.s[len(trace) - 1]
    valeurs = [(origine + s, y) for s, y in profil]
    sommets = sorted(set(ligne.s + [s for s, y in valeurs if 0 < s < ligne.fin]))
    points = []
    for s in sommets:
        x, y, z = ligne.position(s)
        for (u, p), (v, q) in pairwise(valeurs):
            if s >= u:
                y = p + (q - p) * min(1.0, (s - u) / (v - u))
        if not points or dist(points[-1][::2], (x, z)) > 0.001:
            points.append((x, y, z))
    return Axe(points)
