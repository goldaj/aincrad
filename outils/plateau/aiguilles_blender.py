"""Blender, une coque sur disque par niveau de la tour du 007."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import json
from itertools import pairwise
from math import ceil, pi
from fabrique_blender import (
    BLOC,
    FER,
    LAITON,
    LAMPE,
    GRÈS,
    CUIVRE,
    X,
    Y,
    Z,
    anneau,
    equerre,
    radial,
    ÉMAIL,
)
from granit_blender import q, cap
from tours_blender import Tour, chiffre, exporter
from aiguilles_plan import registre, FROID
from aiguilles_parures import banque, decoration, aiguille, NOIR, BLEU, ETAIN, JAUNE, OR


class Salle(Tour):
    tons = (NOIR, BLEU, ETAIN, JAUNE)
    parements = True

    def __init__(self, b):
        super().__init__(b)
        self.h = 4.31 + (self.n % 4) * 0.084
        self.destination = 8 if self.n == 20 else self.n + 1
        self.style = (self.n // 3) % 3

    def portique(self, x, z):
        return not (self.n == FROID and z < 6.0)

    def parement(self, a, b):
        longueur = (b - a).length
        u = (b - a).normalized()
        v = u.cross(Y)
        p = (a + b) * 0.5
        angle = cap(u)
        froid = self.n == FROID and p.z < 6.0
        if froid and p.x > 6.0 and p.x < 12.5:
            return
        if longueur > 0.191:
            self.pose(f"Socle{self.style}", p, angle, (longueur, 1.0, 1.0))
        if longueur > 0.484:
            self.pose(f"Frange{self.style}", p + Y * self.h, angle, (longueur, 1.0, 1.0))
        if longueur < (0.542 if froid else 1.191):
            return
        div = ceil(longueur / 4.641)
        for i in range(div):
            t = a + u * (longueur * (i + 0.5) / div)
            if i:
                self.pose(
                    f"Epine{self.style}", t - u * (0.5 * longueur / div), angle, (1.0, self.h / 4.0, 1.0)
                )
            if min((self.fin - t).length, (self.depart - t).length) < 3.88:
                continue
            if all((t - b).length_squared > (51.3 if froid else 34.1) for b in self.lampes):
                self.pose(f"Bougie{self.n}", t + Y * 1.814, angle)
                self.feu(t + Y * 1.851 + v * 0.856, self.lueur, 7.928, 1.21 if froid else 1.72)
                self.lampes.append(t)
            elif not froid and longueur / div > 2.116 and self.r.random() < 0.563:
                self.pose(f"Gemme{self.n}", t + Y * 2.081, angle)

    def acces(self, p, v, n, haut=False):
        o, c = self.s, self.c
        u = Y.cross(v)
        axes = equerre(u)
        c.bloc(p + Y * 1.35, (2.021, 2.7, 0.177), NOIR, FER, axes)
        o.bloc(p + Y * 1.374, (2.113, 2.761, 0.177), NOIR, BLOC, axes)
        for s in (-1, 1):
            t = p + u * s * 0.453 + Y * 1.204 + v * 0.12
            o.taille_douce(t, (0.891, 2.386, 0.157), self.metal, CUIVRE, axes)
            o.bloc(t + v * 0.083, (0.684, 2.136, 0.069), BLEU, ÉMAIL, axes)
            z = t + v * 0.161
            for k in range(6):
                a = z + Y * (k - 2.5) * 0.301
                o.poutre(a - u * 0.316 * s + Y * 0.151, a + u * 0.316 * s - Y * 0.132, 0.047, ETAIN, LAITON)
            z = p + u * 1.041 * s
            o.bloc(z + v * 0.067 + Y * 1.351, (0.269, 2.707, 0.427), self.pierre, GRÈS, axes)
            o.poutre(z + v * 0.295 + Y * 0.139, z + v * 0.295 + Y * 2.55, 0.043, self.lueur, LAMPE)
            for h in (0.137, 2.417):
                o.bloc(z + Y * h, (0.389, 0.268, 0.633), self.metal, FER, axes)
        o.bloc(p + Y * 2.674, (2.507, 0.654, 0.489), NOIR, FER, axes)
        o.bloc(p + Y * 3.013, (2.421, 0.061, 0.543), self.metal, LAITON, axes)
        texte = p + Y * 2.667 + v * 0.257
        chiffre(o, texte, u, n, self.lueur)
        aiguille(o, p + Y * 1.248 + v * 0.368, u, Y, 0.897, JAUNE, self.lueur)
        if not haut:
            for s in (-1, 1):
                o.poutre(p + u * 1.269 * s + Y * 2.867, p + Y * 3.704, 0.149, self.metal, LAITON, 0.267)
            aiguille(o, p + Y * 3.324 + v * 0.132, u, Y, 0.311, self.metal, self.lueur)

    def courant(self):
        plan = self.d
        self.acces(self.depart - q(plan["regard_bas"]) * 0.942, q(plan["regard_bas"]), self.n)
        self.feu(self.depart + Y * 2.293, self.lueur, 6.864, 1.851)
        voie = plan["axe"][: plan["spirale"]["debut"] + 1]
        for a, b in pairwise(voie):
            p, t = q(a), q(b)
            u = (t - p).normalized()
            v = u.cross(Y)
            longueur = (t - p).length
            for i in range(ceil(longueur / 6.81)):
                m = p + (t - p) * ((i + 0.5) / ceil(longueur / 6.81))
                if (m - self.fin).length > 3.97 and (m - q(plan["stations"][1][1:3])).length > 5.34:
                    self.pose(f"Trace{self.style}", m, cap(-v), 0.821)
            for s in (-1, 1):
                self.s.poutre(
                    p + v * 0.927 * s + u * 1.04 + Y * 0.006,
                    t + v * 0.927 * s - u * 1.04 + Y * 0.006,
                    0.012,
                    self.metal,
                    LAITON,
                    0.033,
                )

    def noyau(self, o, centre, h, chemin, a):
        # Une aiguille d'étain, suspendue, laisse libre le centre de la cage.
        o.fut(centre + Y * 2.511, centre + Y * (h + 2.688), 0.013, 0.217, self.metal, FER, 10)
        for i in range(4):
            u = radial(i * pi * 0.5)
            t = centre + Y * 4.288 + u * 0.253
            aiguille(o, t, u.cross(Y), Y, 1.063, self.metal, self.lueur)
        for j in range(3):
            anneau(o, centre + Y * (h + 1.809 + 0.212 * j), X, Z, 0.711 + 0.138 * j, 0.044, OR, LAITON, 20)
        self.feu(centre + Y * (h + 0.762), self.lueur, 6.148, 1.387)


if __name__ == "__main__":
    sortie, fichier, *_ = sys.argv[sys.argv.index("--") + 1 :]
    plans = json.loads(Path(fichier).read_text(encoding="utf-8"))
    exporter(
        Path(sortie),
        plans,
        "TourAiguilles",
        "aiguilles",
        banque,
        Salle,
        decoration,
        registre,
        (-4440.0, -120.0, 61.0),
        137.0,
    )
