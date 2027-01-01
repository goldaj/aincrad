"""Les mêmes coordonnées servent au façonnage et à la vérification des appuis."""
# ruff: noqa: F403,F405,F401
from friben_suruva_atelier import *
from fabrique_blender import premier_montant
from friben_orients_plan import *
from stachion_detour import passage,banc,couchage,seau,bobine
from stachion_galey_feuilles import bouquet
from stachion_relais_plan import Recul
from friben_suruva_rues import bouquet as fleurs

OCRE,AMBRE,LIÈGE,MUSC="b77538","f7bb45","875138","643a2c"
BRUYERE,SAUGE,GLYCINE,BLE="b85362","4b877a","9c80ba","dab075"
TRONCS=("633f35","634932","774e35","885638","674538","5b392f")
CIMES=(("245342","447b49","79aa54"),("417754","6f9345","a7bf51"),("405a4d","547754","79a152"),
       ("6f8747","bc9742","d98549"))
PETALES=(BRUYERE,LIN,GLYCINE,SAFRAN)


class Site(Ouvrage):
    def __init__(self,g,r,nom):
        self.g,self.sol,self.cle=g,r,"orients_"+nom.lower()
        self.o=g.lot(self.cle,"Orients"+nom)
        self.d=g.lot(self.cle,"ProcheOrients"+nom)
        self.c=g.contact(self.cle,"Orients"+nom)
        self.canop=g.lot(self.cle,"CanopOrients"+nom)
        self.r=Random(801+sum((j+16)*ord(v) for j,v in enumerate(nom)))

    def pied(self,x,z,e=.0):
        return P(x,self.sol.hauteur(x,z)-e,z)

    def ajouter(self):
        self.g.ajouter(self.cle,self.o,self.d,self.c,self.canop)

    def feu(self,p,u,e=1.,ton=CHAUD):
        v=u.cross(Y)
        t=p+v*.367*e
        self.o.poutre(p,t+Y*.341*e,.075*e,NOIX,BOIS)
        lanterne(self.o,t,u,e,ton,BASALTE)
        self.g.eclairer(t+v*.126-Y*.128,ton,6.263,1.337,.019)


def barriere(m,a,b,h=1.054,poteaux=True):
    o,d=m.o,m.d
    m.c.face([a-Y*.073,b-Y*.073,b+Y*(h+.168),a+Y*(h+.168)],LIÈGE,PLEIN)
    o.poutre(a+Y*h,b+Y*h,.133,MIEL,BOIS,.164)
    o.poutre(a+Y*.155,b+Y*.155,.244,MUSC,BOIS,.199)
    if poteaux:
        n=max(1,ceil((b-a).length/1.587))
        for i in range(n):
            p=a.lerp(b,i/n)
            if premier_montant(o,p,'orients',h):
                o.poutre(p,p+Y*(h+.12),.158,NOIX,BOIS)
                disque(d,p+Y*(h+.146),Y,.118,.089,OR,LAITON,7)
            o.poutre(p+Y*.18,a.lerp(b,(i+1)/n)+Y*(h-.11),.072,MIEL,BOIS)


def cone(m,p,h,e,nuance):
    """Une branche courbe et des rameaux découpés sur plusieurs profondeurs."""
    r,o=m.r,m.o
    u=radial(r.random()*tau)
    v=Y.cross(u)
    points=[p,p+u*e*.239+Y*h*.23,p+u*e*.084+Y*h*.449,p+v*e*.443+Y*h*.73,p+Y*h*.914]
    o.courbe(points,(e*.183,e*.149,e*.098,e*.049,.072),MUSC,TRONC,9,lisser=True)
    m.c.fut(p,p+Y*h*.39,e*.184,e*.127,MUSC,PLEIN,9)
    for i in range(9):
        a=radial(i*2.399)
        t=p+Y*h*(.528+.036*i)+a*e*(.746-.049*i)
        t0=points[2] if i<5 else points[3]
        o.courbe([t0,t0.lerp(t,.61)-Y*.617,t],(.097*e,.053*e,.016*e),LIÈGE,TRONC,6)
        o.boule(t,(e*.434,e*.556,e*.413),CIMES[nuance][i%3],LIMBE,7,5)
        bouquet(m.canop,t,e*.77,CIMES[nuance],r,48)
    for i in range(6):
        w=radial(i*pi/3.)
        a=p+w*e*.461
        if hasattr(m,"pied"):
            a=m.pied(a.x,a.z,.137)
        o.fut(p+Y*e*.561,a,e*.149,e*.043,NOIX,TRONC,7)
