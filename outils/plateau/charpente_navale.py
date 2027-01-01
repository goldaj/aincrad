"""Épure d'une barque à deux pointes, en mètres et sans dépendance de rendu.

L'axe local X va de la poupe à l'étrave. Les couples sont échantillonnés
de la quille (v = 0) au plat-bord (v = 1). Y monte, Z change de bord.
"""
from dataclasses import dataclass
from math import cos, isfinite, pi, sin


@dataclass(frozen=True)
class Barque:
    longueur: float
    bau: float
    creux: float
    tonture: float
    couples: int
    virures: int

    def __post_init__(self):
        if not all(isfinite(x) and x>0 for x in (self.longueur,self.bau,self.creux,self.tonture)):
            raise ValueError("Dimensions de la barque")
        if self.longueur<=self.bau or not all(isinstance(n,int) and n>=2 for n in (self.couples,self.virures)):
            raise ValueError("Nombre de couples et de virures ou proportions")
        if self.couples%2==0:
            raise ValueError("Prévoir un maître couple et des membrures de chaque côté")

    def point(self,t,v,bord):
        """t varie de -1 à 1. Les deux extrémités se referment à toute hauteur."""
        if not (-1.<=t<=1. and 0.<=v<=1. and bord in (-1,1)):
            raise ValueError("Point hors des lignes d'eau")
        a=pi*.5*v
        x=self.longueur*.5*t
        # Le fond se relève avant l'étrave. La section passe d'un ventre
        # arrondi à un V de plus en plus ouvert en approchant des bouts.
        e=t*t
        y=self.tonture*e*(1.+.32*t)+self.creux*((1.-.77*e)*(1.-cos(a))+.77*e*v)
        z=self.bau*.5*(1.-e)*((1.-e)*sin(a)+e*v)
        return x,y,bord*z

    def sections(self):
        # Les massifs d'extrémité reçoivent les bouts des lisses.
        return tuple(j*2./(self.couples+1)-1. for j in range(1,self.couples+1))

    def lignes(self,subdivisions=2):
        """Inclure les sections exactes des membrures dans les virures."""
        if not isinstance(subdivisions,int) or subdivisions<1:
            raise ValueError("Nombre de subdivisions")
        n=(self.couples+1)*subdivisions
        return tuple(j*2./n-1. for j in range(n+1))
