"""Insérer des galeries sous un relief déjà triangulé en plan.

Les entrées définissent leur repère local (s vers la voûte, t transversal).
Le sol et le toit sont portés par les mêmes indices de terrain qu'en jeu.
"""
import numpy as np
from scipy.spatial import cKDTree

from secteurs_plan import lisse, meler


class Galeries:
    def __init__(self, profils, seuils):
        self.seuils = seuils
        # Interpoler les cotes, sans confondre hauteur et distance au sol.
        echantillons = []
        for ligne in profils.values():
            a = np.asarray(ligne, dtype=float)
            if a.ndim != 2 or a.shape[1] != 5 or len(a) < 2:
                raise ValueError("Galerie sans gabarit")
            for debut, fin in zip(a, a[1:]):
                n = max(1, int(np.ceil(np.linalg.norm((fin-debut)[[0, 2]]) / 1.7)))
                echantillons.append(np.linspace(debut, fin, n, endpoint=False))
            echantillons.append(a[-1:])
        self.v = np.vstack(echantillons)
        self.rayon = float(self.v[:, 3].max()) + 31.
        self.arbre = cKDTree(self.v[:, [0, 2]])

    def reperes(self, q, marge):
        x, z = q.T
        x1, z1 = q.min(axis=0) - marge
        x2, z2 = q.max(axis=0) + marge
        for n, i, a, y, b, ux, uz in self.seuils:
            if x1 <= a <= x2 and z1 <= b <= z2:
                yield n, i, y, (x-a)*ux+(z-b)*uz, abs((x-a)*uz-(z-b)*ux)

    def affiner(self, q, pas):
        masque = np.zeros(len(q), dtype=bool)
        for _, _, _, s, t in self.reperes(q, 45.):
            masque |= (np.abs(s) < 15.+pas*2.) & (t < 10.+pas*2.)
        return masque

    def hauteur(self, q, h):
        d, k = self.arbre.query(q, distance_upper_bound=self.rayon)
        m = d < self.rayon
        a = self.v[k[m]]
        # Marge continue de pierre au-dessus de l'extrados et des salles.
        nature = h.copy()
        h[m] = meler(h[m], np.maximum(h[m], a[:, 1]+a[:, 4]+2.1),
                     lisse(a[:, 3]+30., a[:, 3]+4., d[m]))
        for _, _, y, s, t in self.reperes(q, 102.):
            # Devant le linteau, ramener le chemin sous le radier. Au-delà,
            # la fine ligne de coupe sépare le sol de la couverture rocheuse.
            # Le chemin extérieur tourne parfois dès son premier segment.
            # Restituer la pente naturelle derrière la porte, sans y appliquer
            # la couverture de 8 m réservée aux tronçons enterrés.
            r = np.hypot(s, t)
            h = meler(h, nature, lisse(64., 43., r)*lisse(.0, -2., s))
            front = y-.025+8.23*lisse(4.65, 8.6, t)*lisse(-3., 1.65, s)
            dos = y+8.025+.48*lisse(3., 12., s)
            h = meler(h, np.where(s < 2.4, front, dos),
                      lisse(-52., -8., s)*lisse(25., 8., s)*lisse(29., 11., t))
        return h

    def ouvrir(self, tuile):
        for voie, bout, _, s, t in self.reperes(tuile.q, 12.):
            faces = tuile.faces
            section = s[faces]
            # Ne retirer que les triangles du ressaut, derrière le portail.
            retire = (section.min(axis=1) < 2.4) & (section.max(axis=1) >= 2.4)
            retire &= t[faces].min(axis=1) < 4.65
            if not retire.any():
                continue
            tuile.faces = faces[~retire]
            if len(np.unique(tuile.faces)) != len(tuile.q):
                raise ValueError(f"Sommet isolé à la bouche {voie}/{bout}")
