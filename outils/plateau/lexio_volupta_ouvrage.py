"""Atelier du littoral, pâte blanche, faïence, ferronneries et menuiserie."""
# ruff: noqa: F401,F403,F405
from math import sin,cos,tau,pi,sqrt,ceil,atan2
from random import Random
from fabrique_blender import (
    Fabrique,ROOT,point as P,X,Y,Z,radial,equerre,pale,disque,anneau,melange,lanterne,
    feuille,cintre,cable,PLEIN,BOIS,GRÈS,TOILE,CHAUX,ÉMAIL,LAITON,ÉTOFFE,FER,TERRE,LAMPE,
    VITRE,ROC,TRONC,CUIVRE,FRUIT,LIMBE,PETALE,TUILE)
from stachion_rues import cadre
from karluin_rue import banne,pot,gerbe
from karluin_verger import brassee
from lexio_volupta_plan import *

NACRE,SEL,CREME,TUF,SABLE="fff5de","f2e7d3","ead8b9","d5b68b","bc956f"
PETROLE,INDIGO,LAGON,CIEL,PEAU="23525a","344776","1e8885","67a8ab","79b9af"
ROSE,SAFRAN,CORAIL,PRUNE,OR="c04165","e68833","c9583f","6d3453","e4aa47"
BRAISE,CHENE,MIEL,CHÂTAIGNE,FERRE="943d29","6d3927","b37340","975337","253543"
TERRASSES=("908154","687536","447346","255b54")
FEUX=("ffc771","ffbb68","ffe6a9")
TENTURES=(LAGON,CORAIL,INDIGO,PRUNE,SAFRAN,"38838f","8e3744","588557","4277a3")
JASMIN=("db3651","e54b60","fea344","ffeacb","e24e88")
ORIGINE=P(0.,0.,0.)


class Lot:
    """Un groupe fixe ou un modèle libre répliqué par le plateau."""
    def __init__(self,g,cle,nom,modele=False):
        self.g,self.cle,self.nom=g,cle,nom
        self.modele=modele
        self.r=Random(1127+sum((j+7)*ord(v) for j,v in enumerate(nom)))
        self.o=g.lot(cle,nom,modele=modele)
        self.c=g.contact(cle,nom)
        self.d=g.lot(DETAIL if modele else cle,"Proche"+nom,modele=modele)

    def ajouter(self,*annexes):
        self.g.ajouter(self.cle,self.o,self.c,*annexes)
        self.g.ajouter(DETAIL if self.modele else self.cle,self.d)

    def bloc(self,p,dims,col=SEL,mat=CHAUX,u=X):
        self.o.bloc(p,dims,col,mat,equerre(u))
        self.c.bloc(p,dims,col,PLEIN,equerre(u))

    def fut(self,p,h,r,col=SEL):
        self.c.fut(p,p+Y*h,r*1.23,r*1.174,SEL,PLEIN,8)
        for a,b,x,y,c in ((0.,.236,1.368,1.368,INDIGO),(.236,.548,1.344,.964,CREME),
                          (.548,h-.56,.943,.812,col),(h-.56,h-.256,.853,1.288,col),
                          (h-.256,h,1.391,1.391,CREME)):
            self.o.fut(p+Y*a,p+Y*b,r*x,r*y,c,GRÈS,10)
        for t,e in ((.241,1.362),(.584,1.051),(h-.263,1.389)):
            disque(self.d,p+Y*t,Y,r*e,.059,OR,LAITON,10)

    def lampe(self,p,u=X,e=1.,energie=1.38,rayon=7.8):
        lanterne(self.o,p,u,e,FEUX[0],FERRE)
        if not self.modele:
            self.g.eclairer(p-Y*.242,FEUX[0],rayon,energie,.037)


def poser(g,cle,nom,p,angle=0.,e=1.,distance=0,proche=83):
    g.pose(cle,nom,p,angle,e,distance)
    g.pose(DETAIL,"Proche"+nom,p,angle,e,proche)


def chevron(o,p,u,v,a,h,col,mat=ÉMAIL):
    o.face([p-u*a,p-v*h,p+u*a,p+v*h],col,mat)


def treillis(o,d,p,u,l,h,col=PETROLE,n=6):
    v=u.cross(Y)
    for y in (0.,h):
        o.bloc(p+Y*y,(l+.115,.097,.128),col,FER,equerre(u))
    for k in range(n+1):
        a=p+u*(k/n-.5)*l
        o.bloc(a+Y*h*.5,(.063,h,.066),col,FER,equerre(u))
        if k==n:
            break
        t=a+u*(.5*l/n)+Y*h*.5
        for sign in (-1,1):
            b=u*(l/n*.5)+Y*(h*.441*sign)
            d.poutre(t-b,t+b,.033,col,FER)
        disque(d,t,v,.082,.102,OR,LAITON,4)


def touffe(o,p,r,e=1.,col=ROSE,n=12):
    """Marguerites de céramique et corolles sur tiges, jusque sous le vent."""
    for i in range(n):
        u=radial(2.399*i+r.uniform(-.135,.135))
        v=u.cross(Y)
        t=p+u*r.uniform(.055,.177)*e
        a=(Y*r.uniform(.165,.486)+u*r.uniform(.188,.428))*e
        feuille(o,t,a,v*r.uniform(.078,.132)*e,r.choice(TERRASSES),14.)
        if i%3:
            continue
        q=t+a*.652+Y*r.uniform(.16,.29)*e
        o.poutre(t,q,.018*e,TERRASSES[1],TRONC)
        w=(u-Y*.593).normalized()
        for k in range(5):
            m=(v*cos(k*tau/5)+w*sin(k*tau/5))
            b=(-v*sin(k*tau/5)+w*cos(k*tau/5))
            o.face([q-m*.009*e,q-b*.035*e+m*.058*e,q+m*.117*e+Y*.018*e,
                    q+b*.035*e+m*.058*e],melange(col,r.uniform(.812,1.187)),PETALE)
        disque(o,q+Y*.013*e,Y,.035*e,.024*e,OR,FRUIT,5)


def poterie(lot,p,e,col):
    pot(lot.o,p,.44*e,.894*e,col,True)
    lot.c.bloc(p+Y*.415*e,(.768*e,.839*e,.768*e),col)
    touffe(lot.o,p+Y*.86*e,lot.r,e*1.36,lot.r.choice(JASMIN),15)


def pied(lot,x,y,z,ton,haut=2.53):
    p=P(x,y,z)
    lot.fut(p,haut,.201,SEL)
    disque(lot.o,p+Y*haut,Y,.284,.148,ton,ÉMAIL,8)
    lot.lampe(p+Y*(haut+.472),X,1.138)


def rosace(o,p,u,v,r,ton,centre=OR,n=7):
    axe=u.cross(v)
    disque(o,p,axe,r,.064,ton,ÉMAIL,n*2)
    for j in range(n):
        a=j*tau/n
        i=u*cos(a)+v*sin(a)
        k=axe.cross(i)
        chevron(o,p+axe*.046+i*r*.586,i,k,r*.331,r*.143,NACRE)
    disque(o,p+axe*.053,axe,r*.228,.041,centre,LAITON,9)
