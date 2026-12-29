"""Petits peuplements composés en mètres, par bandes libres ou par taches.

La graine d'une station ne dépend ni de son secteur ni du nombre de stations.
Les exclusions et le rattachement au relief restent confiés au semis de l'étage.
"""

from math import cos, sin, tau, hypot
from random import Random

import numpy as np

from flore_especes import SOL, ARBRES
from flore_bordures import carte


class Station:
    def __init__(self, cle, libre=lambda x, z, r: True):
        self.r = Random(cle)
        self.libre = libre
        self.tiges = []
        self.herbes = []
        self.cercles = {}

    def pied(self, x, z, rayon, essence, distance=0.71):
        """Éviter l'empilement régulier des couronnes sans isoler chaque sujet."""
        if not self.libre(x, z, rayon):
            return False
        i, j = int(x // 16), int(z // 16)
        for a in range(i - 1, i + 2):
            for b in range(j - 1, j + 2):
                for u, v, e in self.cercles.get((a, b), ()):
                    if (x - u) ** 2 + (z - v) ** 2 < ((e + rayon) * distance) ** 2:
                        return False
        self.cercles.setdefault((i, j), []).append((x, z, rayon))
        self.tiges.append((*carte(x, z), rayon, essence))
        return True

    def bande(self, ligne, largeur, rayon, palette, densite=0.84, distance=0.74):
        """Courbes brisées. Les essences d'accompagnement occupent le bas de la bande."""
        r = self.r
        for (u, v), (x, z) in zip(ligne, ligne[1:]):
            dx, dz = x - u, z - v
            longueur = hypot(dx, dz)
            quantite = round(longueur * largeur * densite / (rayon * rayon))
            for _ in range(quantite):
                t = r.random()
                a = r.triangular(-1.0, 1.0, 0.0)
                dec = a * largeur / longueur
                essence = r.choice(palette)
                e = rayon * r.uniform(0.57, 1.42) * (1.0 - 0.31 * abs(a))
                self.pied(u + dx * t + dz * dec, v + dz * t - dx * dec, e, essence, distance)

    def semer(self, x, z, e, genre, angle=None):
        if self.libre(x, z, 0.0):
            self.herbes.append(
                (*carte(x, z), e, SOL.index(genre), self.r.random() * tau if angle is None else angle)
            )

    def touffe(self, x, z, rx, rz, n, especes, e=1.0, angle=0.0):
        """Épaisseur variable, touffe arrondie, lisière à bords moins réguliers."""
        ca, sa = cos(angle), sin(angle)
        for _ in range(n):
            t = self.r.random() * tau
            f = self.r.triangular(0.0, 1.24, 0.583)
            dx, dz = cos(t) * rx * f, sin(t) * rz * f
            self.semer(
                x + dx * ca - dz * sa,
                z + dz * ca + dx * sa,
                e * self.r.uniform(0.63, 1.24),
                self.r.choice(especes),
            )

    def planter(self, semis, nom):
        if self.tiges:
            if not all(0 <= item[-1] < len(ARBRES) for item in self.tiges):
                raise ValueError(f"{nom} · essence inconnue")
            semis.arbres(np.asarray(self.tiges), "lisiere-" + nom)
        semis.installer_plantes(self.herbes, "lisiere-" + nom)
