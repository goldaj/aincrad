"""Les deux volées extérieures de Dalhari. Implantations V2, cotes du projet."""
from __future__ import annotations

from math import cos, pi, sin
from typing import NamedTuple


class Seuil(NamedTuple):
    x: float
    z: float
    cote: float
    angle: float
    recul: float
    assises: int
    marches: int
    giron: float
    hauteur: float

    def lignes(self):
        """Bords bas et haut suivant l'axe sortant, cote de dessus en mètres.

        Les petites rainures entre pierres restent dans l'emprise du rang.
        Le premier rang est celui que le visiteur atteint depuis la route.
        """
        for i in reversed(range(self.assises)):
            yield [.51+i*1.21, .51+(i+1)*1.21, self.cote+.0845-i*.007]
        for j in range(1, self.marches+1):
            yield [.51-j*self.giron, .51-(j-1)*self.giron, self.cote+.0845-self.hauteur*j]

    def appuis(self):
        """Biseau pour la capsule, sur le modèle de l'escalier de Rēzeru."""
        rangs=list(self.lignes())
        for i,(b,e,y) in enumerate(rangs):
            interieur=i+1<len(rangs)
            if interieur:
                yield [b-.18,b+.18,rangs[i+1][2],y]
            yield [b+.18 if interieur else b,e-.18,y,y]
            if i==0:
                yield [e-.18,e,y,self.cote-.014]

    def assise(self, local):
        x,z=local(self.x,self.z)
        c,s=cos(self.angle),sin(self.angle)
        return {"pivot":[round(x+self.recul*s,5),round(z-self.recul*c,5)],
                "axe":[round(c,8),round(s,8)],"largeur":10.264,"avant":self.assises,
                "rangs":[[round(v,5) for v in ligne] for ligne in self.lignes()],
                "appuis":[[round(v,5) for v in ligne] for ligne in self.appuis()]}


SEUILS = {
    "Ruines":Seuil(2292.,-1592.,8.51,.68,1.4,3,7,.701,.151),
    "Sortie":Seuil(2130.,-1791.,22.4,.55+pi,6.85,9,9,.553,.167),
}
