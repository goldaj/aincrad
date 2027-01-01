"""Ligne de foulée d’un escalier à quatre volées droites autour d’un vide."""
from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class JourCarre:
    """Rayon de la ligne des paliers, longueur des demi-paliers et largeur utiles."""
    rayon: float
    demi_palier: float
    largeur: float
    marches: int
    hauteur: float
    tours: int

    def __post_init__(self):
        if not (type(self.tours) is int and type(self.marches) is int and self.tours>0 and self.marches>0):
            raise ValueError("Nombre de marches ou de tours")
        if not all(isfinite(x) and x>0. for x in (self.rayon,self.hauteur,self.demi_palier,self.largeur)):
            raise ValueError("Dimensions non positives ou non finies")
        if self.demi_palier<self.largeur*.5 or self.demi_palier>=self.rayon:
            raise ValueError("Le virage ne tient pas sur le palier")

    @property
    def levee(self):
        return self.hauteur*self.marches

    @property
    def denivele(self):
        return self.levee*4*self.tours

    @property
    def giron(self):
        return (self.rayon-self.demi_palier)*2/self.marches

    def parcours(self,x,y,z):
        """Départ vers l’ouest au coin sud-est, retour au-dessus de ce même coin."""
        r=self.rayon
        p=self.demi_palier
        def poser(i,a,h,b):
            for _ in range(i%4):
                a,b=-b,a
            return round(x+a,5),round(y+h,5),round(z+b,5)
        yield poser(0,r,0.,r)
        for i in range(4*self.tours):
            yield poser(i,r-p,i*self.levee,r)
            yield poser(i,p-r,(i+1)*self.levee,r)
            yield poser(i,-r,(i+1)*self.levee,r)
