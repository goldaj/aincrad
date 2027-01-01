"""Paramètres des pierres de bord de voie et réserves au sol du cinquième.

Les dimensions horizontales sont celles des volumes avant adaptation au
terrain. La profondeur de scellement est commune à la pose et au modèle.
"""
from typing import NamedTuple
from math import atan2, pi
from assise_sol import assise_sol
from karluin_parcelles import Emprise
from rovia_lieux import Ligne


class Forme(NamedTuple):
    genre: str
    largeur: float
    profondeur: float
    ancrage: float
    perte: float
    hauteur: float


FORMES=(
    Forme("mur",8.13,1.76,1.72,.87,6.42),
    Forme("mur",10.35,1.71,1.78,.98,9.33),
    Forme("mur",6.45,1.49,1.31,.61,4.23),
    Forme("mur",12.12,2.24,2.08,1.11,14.61),
    Forme("passage",9.72,2.73,1.65,.91,9.26),
    Forme("passage",14.29,3.64,2.01,1.21,15.61),
    Forme("passage",7.23,1.87,1.438,.72,6.53),
    Forme("passage",11.362,2.72,1.87,1.08,10.53),
    Forme("pilier",3.31,3.31,1.276,.61,9.77),
    Forme("pilier",2.63,2.63,1.217,.42,4.376),
    Forme("pilier",4.87,4.87,1.911,.764,18.48),
    Forme("pilier",2.24,2.24,1.134,.33,6.337),
    Forme("éboulis",4.83,2.73,.98,.48,1.41),
    Forme("éboulis",6.71,2.311,1.167,.49,2.08),
    Forme("éboulis",3.96,2.31,.81,.39,.87),
    Forme("éboulis",6.12,3.114,1.039,.532,2.41),
    Forme("borne",1.17,1.17,.73,.291,2.972),
    Forme("borne",1.36,1.36,.71,.326,3.56),
    Forme("borne",1.38,1.38,.69,.36,1.579),
    Forme("borne",1.67,1.67,.88,.36,4.21),
)
MASSE="lambeaux"
REHAUT="vestiges_fins"
MOUSSES_RUE="touffes_antiques"


def cadre(ligne,d,ecart,base=7.21):
    """La face +Z regarde la chaussée, quel que soit le bord de pose."""
    x,z=ligne.travers(d,ecart,base=base)
    a,b=ligne.point(d-base)
    c,e=ligne.point(d+base)
    angle=atan2(e-b,c-a)+(pi if ecart<0. else .0)
    return x,z,angle


def sceller(sol,hauteur,k,x,z,angle,e,*,marge=.24):
    """Tester la chaussée avant la pente. Une place refusée reste disponible."""
    genre,l,b,h,p,sommet=FORMES[k]
    sx,sy,sz=(e,e,e) if isinstance(e,(int,float)) else e
    q=Emprise(x,z,l*sx+.49,b*sz+.49,angle,genre)
    if not sol.disponible(q,marge): return None
    appui=assise_sol(hauteur,x,z,angle,l*sx,b*sz,fondation=h*sy,enfouissement=p*sy)
    if appui is None or appui.y+(sommet+.77)*sy>=108.44: return None
    sol.reserver(q)
    return round(appui.y,5)


def placer(inscrire,k,x,y,z,angle,e):
    t=f"{k:02d}"
    inscrire(MASSE,"Pan"+t,x,y,z,angle,e,0 if k<12 else 213)
    inscrire(REHAUT+str(k//5),"Eclat"+t,x,y,z,angle,e,137 if k<12 else 107)
    inscrire(MOUSSES_RUE,"CanopPan"+t,x,y,z,angle,e,122)
