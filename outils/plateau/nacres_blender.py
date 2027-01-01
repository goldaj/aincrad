"""Volumes des Nacres et quatre rampes communes pour les vingt niveaux."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import json
from itertools import pairwise
from math import ceil, cos, sin, tau
from fabrique_blender import X, Y, Z, radial, equerre, disque, anneau, FER, LAITON, LAMPE
from granit_blender import q, cap
from tours_blender import Tour, chiffre, exporter
from nacres_plan import registre, CENTRE, SOL, TONS
from nacres_parures import ENCRE, BLEU, JADE, OR, PERLE, parures
from nacres_objets import decoration


class Rampe(Tour):
    """Un dessin canonique par quartier. Tous tournent de +X vers +Z."""

    tons = ENCRE, BLEU, JADE, OR

    def __init__(self, modele, style, escalier, hauteur):
        n = style * 5 + 1
        pierre, lueur, metal = TONS[style]
        rayon = escalier["rayon"]
        m = escalier["marches"]
        axe = [[rayon * cos(i * tau / m), rayon * sin(i * tau / m)] for i in range(m + 1)]
        plan = dict(
            numero=n,
            cle="temoin",
            centre=[0.0, 0.0, 0.0],
            pierre=pierre,
            lueur=lueur,
            bas=axe[0],
            axe=axe,
            spirale=dict(escalier, centre=[0.0, 0.0], debut=0),
            cotes=[hauteur * i / m for i in range(m + 1)],
            lumieres=[],
        )
        super().__init__(dict(plan=plan, metal=metal))
        self.modele = modele

    def lot(self, nom, groupe=None):
        if nom == "Escalier":
            return self.modele
        return super().lot(nom, groupe)

    def sas(self, h, r, e):
        # Chaque palier génère ce seuil à sa position réelle et à sa propre hauteur.
        return

    def noyau(self, o, t, h, chemin, a):
        o.fut(t + Y * 2.761, t + Y * (h + 2.882), 0.038, 0.226, self.metal, FER, 9)
        for j in range(7):
            v = radial(j * tau / 7)
            o.courbe(
                [
                    t + Y * 2.833,
                    t + Y * 3.911 + v * 0.697,
                    t + Y * 5.12 + v * 0.812,
                    t + Y * 6.831 + v * 0.114,
                ],
                (0.038, 0.063, 0.078, 0.031),
                self.metal,
                LAITON,
                6,
            )
            centre = t + Y * 4.847 + v * 0.703
            o.boule(centre, (0.154, 0.237, 0.154), self.lueur, LAMPE, 7, 4)
        o.boule(t + Y * 4.111, (0.376, 0.528, 0.376), PERLE, LAMPE, 9, 5)
        for j in range(2):
            anneau(o, t + Y * (3.816 + j * 1.651), X, Z, 0.928, 0.041, OR, LAITON, 22)


def banque(mat, lots):
    e = lots[0]["plan"]["spirale"]
    hauteur = lots[0]["plan"]["cotes"][-1]
    for b in lots:
        d = b["plan"]
        v = d["spirale"]
        m = v["debut"]
        if any(v[k] != e[k] for k in ("marches", "largeur", "rayon", "tours")) or v["tours"] != 1.0:
            raise ValueError(f"{d['cle']} · construire un nouveau profil de rampe")
        # La translation et la rotation sont les seules transformations autorisées.
        p = q(v["centre"])
        u = (q(d["axe"][m]) - p).normalized()
        for i, (pt, y) in enumerate(zip(d["axe"][m:], d["cotes"][m:], strict=True)):
            a = i * tau / v["marches"]
            attendu = p + (u * cos(a) + u.cross(Y) * sin(a)) * v["rayon"]
            if (q(pt) - attendu).length > 0.000084 or abs(y - hauteur * i / v["marches"]) > 0.000019:
                raise ValueError(f"{d['cle']} · giron {i} hors profil")

    def rampe(o, i):
        Rampe(o, i, e, hauteur).colimacon()

    return parures(mat, rampe)


class Salle(Tour):
    tons = ENCRE, BLEU, JADE, OR
    parements = True

    def __init__(self, b):
        super().__init__(b)
        self.style = (self.n - 1) // 5
        self.h = 4.426 + 0.067 * (self.n % 4)
        self.destination = 9 if self.n == 20 else self.n + 1

    def nom_portique(self):
        return f"Portique{self.style}"

    def colimacon(self):
        # Les contacts proviennent de chaque giron coté, les quatre rampes portent le détail.
        super().colimacon(f"Rampe{self.style}")

    def parement(self, a, b):
        w = (b - a).length
        if w < 0.184:
            return
        u = (b - a).normalized()
        v = u.cross(Y)
        p = (a + b) * 0.5
        angle = cap(u)
        self.pose(f"Frise{self.style}", p, angle, (w, 1.0, 1.0))
        if w < 0.735:
            return
        self.pose(f"Frise{self.style}", p + Y * (self.h - 0.404), angle, (w, 0.8, 1.186))
        div = ceil(w / 4.318)
        for j in range(div):
            t = a + u * (w * (j + 0.5) / div)
            if min((self.fin - t).length, (self.depart - t).length) < 3.771:
                continue
            if all((t - z).length_squared > 34.841 for z in self.lampes):
                self.pose(f"Veilleuse{self.style}", t + Y * 1.966, angle)
                self.feu(t + v * 0.883 + Y * 1.937, self.lueur, 7.976, 1.695)
                self.lampes.append(t)
            elif w / div > 2.341 and j % 2 == 0:
                self.pose(f"Fleur{self.style}", t + Y * 2.184, angle)
            if j:
                seuil = t - u * (w * 0.5 / div)
                self.s.poutre(seuil + Y * 0.423, seuil + Y * (self.h - 0.363), 0.079, self.metal, LAITON)

    def acces(self, p, v, n, haut=False):
        u = Y.cross(v)
        self.pose(f"Vantail{self.style}", p, cap(u))
        self.c.bloc(p + Y * 1.331, (2.207, 2.658, 0.197), ENCRE, FER, equerre(u))
        chiffre(self.s, p + v * 0.261 + Y * 2.726, u, n, self.lueur)
        if not haut:
            for s in (-1, 1):
                self.s.poutre(
                    p + u * 1.254 * s + Y * 2.954, p + Y * 3.647, 0.122, self.metal, LAITON, 0.186
                )
            disque(self.s, p + Y * 3.261 + v * 0.096, v, 0.179, 0.153, self.lueur, LAMPE, 11)
            self.feu(p + v * 1.248 + Y * 2.645, self.lueur, 6.322, 1.922)

    def courant(self):
        v = q(self.d["regard_bas"])
        self.acces(self.depart - v * 0.977, v, self.n)
        voie = self.d["axe"][: self.d["spirale"]["debut"] + 1]
        halte = q(self.d["stations"][1][1:3])
        for a, b in pairwise(voie):
            p, t = q(a), q(b)
            u = (t - p).normalized()
            v = u.cross(Y)
            w = (t - p).length
            for s in (-1, 1):
                self.s.poutre(
                    p + u * 0.763 + v * (0.932 * s) + Y * 0.004,
                    t - u * 0.763 + v * (0.932 * s) + Y * 0.004,
                    0.009,
                    self.metal,
                    LAITON,
                    0.037,
                )
            m = ceil(w / 6.641)
            for i in range(m):
                z = p + u * (w * (i + 0.5) / m)
                if (self.fin - z).length > 4.382 and (halte - z).length > 3.619:
                    self.pose(f"Trace{self.style}", z, cap(-v), 0.923)


if __name__ == "__main__":
    sortie, lot, *_ = sys.argv[sys.argv.index("--") + 1 :]
    exporter(
        Path(sortie),
        json.loads(Path(lot).read_text(encoding="utf-8")),
        "TourNacres",
        "nacres",
        banque,
        Salle,
        decoration,
        registre,
        (CENTRE[0], -CENTRE[1], SOL + 50.0),
        138.0,
    )
