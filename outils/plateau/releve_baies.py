"""Relever les ouvertures directement sur la maison, y compris les axes désaxés et les échelles par côté."""

from dataclasses import dataclass
from math import hypot, sin, cos, atan2, pi
from bati_formes import Facade
from fenetres_logis import repere, cap, position
from interieurs_001_blender import Interieur


@dataclass(frozen=True)
class Jour:
    x: float
    z: float
    angle: float
    bas: float
    w: float
    h: float
    fleche: float
    fond: str
    bois: str
    porte: bool
    paire: bool
    bandeau: bool

    @property
    def haut(self):
        return self.bas + self.h

    @property
    def normale(self):
        return -sin(self.angle), cos(self.angle)


class Releve(Facade):
    """La recette extérieure reste l'unique auteur des mesures. Ne rien exporter ni écrire lors du relevé."""

    def __init__(self, modele, position_bourg, facade):
        super().__init__(modele + "_0", "Architecture")
        g = self.g = position(modele + "_0", *position_bourg)
        self.sx = hypot(g[0], g[8])
        self.sz = hypot(g[2], g[10])
        self.sy = g[5]
        if abs(g[0] * g[2] + g[8] * g[10]) > 1e-4 or min(self.sx, self.sy, self.sz) < 0.0001:
            raise ValueError(f"{modele} · échelle ou axes incorrects")
        self.jours = []
        facade(self)

    def face(self, *args, **kw):
        pass

    def relever_baie(self, x, y, z, w, h, haut, vitre, bois, porte, paire, bandeau):
        c, s, o = self.base or (1.0, 0.0, (0.0, 0.0, 0.0))
        if abs(c * s) > 1e-5:
            raise ValueError("Le relevé des bâtiments quadrangulaires attend des tableaux orthogonaux.")
        self.jours.append(
            Jour(
                (o[0] + c * x - s * z) * self.sx,
                (o[2] + s * x + c * z) * self.sz,
                atan2(s, c),
                (o[1] + y) * self.sy,
                w * hypot(c * self.sx, s * self.sz),
                h * self.sy,
                haut * self.sy,
                vitre,
                bois,
                porte,
                paire,
                bandeau,
            )
        )

    def orienter(self, seuil):
        """Le panneau de rue détermine le seuil, l'axe de la pièce et le sens des autres baies."""
        x, z, a = self.x, self.z, self.a = seuil.x, seuil.z, seuil.angle
        c, s = cos(a), sin(a)
        return [
            Jour(
                round((f.x - x) * c + (f.z - z) * s, 6),
                round((f.z - z) * c - (f.x - x) * s, 6),
                (f.angle - a + pi) % (2 * pi) - pi,
                f.bas,
                f.w,
                f.h,
                f.fleche,
                f.fond,
                f.bois,
                f.porte,
                f.paire,
                f.bandeau,
            )
            for f in self.jours
        ]

    def ancrer(self, jour):
        a = cap(self.g) + jour.angle
        return repere(self.g, jour.x / self.sx, jour.z / self.sz), (-sin(a), cos(a))

    def ouvrir(self, numero, titre, rue, court, seuil, *, ambiance="boutique", recul=2.416, accueil=1.89):
        pos, axe = self.ancrer(seuil)
        d = Interieur(numero, titre, rue, pos, axe, ambiance=ambiance, recul=recul)
        d.plan.update(
            court=court,
            superpose=True,
            largeur_entree=seuil.w * 0.5 + 0.168,
            largeur_sortie=seuil.w * 0.5 + 0.184,
            portee=recul + 0.631,
            accueil=accueil,
        )
        return d
