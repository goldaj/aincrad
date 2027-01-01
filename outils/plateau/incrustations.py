"""Découper des incrustations dans un plan orienté, au sol ou sur un panneau.

Les coordonnées sont en mètres. Chaque lit ajoute deux millimètres au nu
de la pierre. Travailler dans le repère du lieu conserve une arête nette
même loin du centre du plateau. Les profils et palettes restent chez l'appelant.
"""

from math import cos, sin, tau

from maillage import X, Y, Z, ÉMAIL, LAITON, melange


class Marqueterie:
    def __init__(self, lot, origine, orfin, u=X, v=Z, normale=Y, pas=0.002):
        self.o, self.centre, self.orfin = lot, origine, orfin
        self.u, self.v, self.n, self.pas = u, v, normale, pas

    def axe(self, angle):
        return self.u * cos(angle) + self.v * sin(angle)

    def plan(self, lit):
        return self.centre + self.n * (lit * self.pas)

    def facette(self, points, ton, lit, mat=ÉMAIL):
        self.o.face([self.plan(lit) + p for p in points], ton, mat)

    def eclat(self, p, a, l, w, ton, lit, mat=ÉMAIL):
        """Deux facettes d'un losange taillé."""
        u, v = self.axe(a) * l, self.axe(a + tau / 4) * w
        for s in (-1, 1):
            self.facette([p - u, p + v * s, p + u], melange(ton, 0.885 + s * 0.16), lit, mat)

    def bague(self, r, largeur, lit, *, centre=None, arc=(0, tau), n=48, ton=None, mat=LAITON, ovale=1.0):
        """Bande entre deux rayons. Une largeur égale au rayon donne un disque."""
        if not 0 < largeur <= r or n < 2:
            raise ValueError("Épaisseur ou découpe de l'anneau incorrecte")
        q = self.plan(lit)
        if centre is not None:
            q = q + centre
        precedent = interieur = None
        for i in range(n + 1):
            a = arc[0] + (arc[1] - arc[0]) * i / n
            u = self.u * cos(a) + self.v * (sin(a) * ovale)
            t = q + u * r
            b = q + u * (r - largeur)
            if precedent is not None:
                points = [precedent, t, b]
                if r > largeur:
                    points.append(interieur)
                self.o.face(points, ton or self.orfin, mat)
            precedent, interieur = t, b

    def ruban(self, ligne, largeur, ton, lit, *, bord=0.025, mat=ÉMAIL):
        """Tracer un filet à bords dorés. Ligne ouverte à demi-largeur fixe ou variable."""
        largeurs = [largeur] * len(ligne) if isinstance(largeur, (float, int)) else largeur
        if len(ligne) < 2 or min(largeurs) <= 0 or bord < 0:
            raise ValueError("Profil d'incrustation incorrect")
        p = self.plan(lit)
        dernier = None
        for i, (q, l) in enumerate(zip(ligne, largeurs, strict=True)):
            tangent = ligne[min(len(ligne) - 1, i + 1)] - ligne[max(0, i - 1)]
            d = self.n.cross(tangent).normalized()
            if d.length_squared < 0.99:
                raise ValueError("Rebroussement sans tangente")
            b = max(l * 0.36, l - bord)
            profil = (-l, -b, b, l) if bord else (-l, l)
            courant = [p + q + d * j for j in profil]
            if dernier is not None:
                for j in range(len(profil) - 1):
                    dore = bord and j != 1
                    self.o.face(
                        [dernier[j], courant[j], courant[j + 1], dernier[j + 1]],
                        self.orfin if dore else ton,
                        LAITON if dore else mat,
                    )
            dernier = courant
