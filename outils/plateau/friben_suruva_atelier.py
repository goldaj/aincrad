"""Silhouettes partagées, ferronneries proches et constructions propres à Suruva."""
# ruff: noqa: F403,F405,F401
from fabrique_blender import *
from fabrique_blender import point as P
from friben_suruva_plan import *
from lexio_ville_atelier import solide, etoile, croisee, rosace
from stachion_galey_ouvrage import Lot as Ouvrage
from stachion_rues import cadre
from gradins_blender import gradins

BASALTE,ARDOISE_BLEUE,VERTDEGRIS,CHARDON="3c4051","395165","306b6a","96565a"
LIN,CRAIE,SAFRAN,POMME,ROUILLE="ece0be","fff3d4","dfa845","9fb754","ae5637"
IF,NOIX,VEINE,LIERRE,CIEL="1f574b","583432","824836","427651","74afba"
BRONZE="b3925a"
OR,CHAUD,MIEL,ANIS,PRUNE="d5a14a","ffbe6e","ae7242","dee891","843756"
COMBLES=("235866","b05542","448474","654451","4a5e79","804352")
CHAUX_BOURG=("e6cea2","c98d67","d8bb82","b7c3ad","f3dfb8","cc9e83")


class Motif(Ouvrage):
    """Deux niveaux de détail, un seul volume de contact et une pose commune."""
    def __init__(self,g,nom,banque=OMBRES):
        self.g,self.nom,self.cle=g,"Suruva"+nom,banque
        self.o=g.lot(banque,self.nom,"Suruva",modele=True)
        self.d=g.lot(FINS,"Proche"+self.nom,"Finitions de Suruva",modele=True)
        self.c=g.contact(banque,self.nom)
        self.r=Random(842+sum((j+7)*ord(v) for j,v in enumerate(nom)))

    def enregistrer(self):
        self.g.ajouter(self.cle,self.o,self.c)
        self.g.ajouter(FINS,self.d)
        return self

    def poser(self,q,a=0.,e=1.,fin=72):
        self.g.pose(self.cle,self.nom,q,a,e)
        if self.d.faces:
            self.g.pose(FINS,self.d.nom,q,a,e,fin)


class Lot(Ouvrage):
    def __init__(self,g,cle,nom):
        self.g,self.cle=g,"suruva_"+cle
        self.o=g.lot(self.cle,"Suruva"+nom)
        self.d=g.lot(self.cle,"ProcheSuruva"+nom)
        self.c=g.contact(self.cle,"Suruva"+nom)
        self.r=Random(8162+sum((j+1)*ord(v) for j,v in enumerate(cle)))

    def feu(self,p,u,e=1.,ton=CHAUD):
        v=u.cross(Y)
        p0=p+v*.367*e
        self.o.poutre(p,p0+Y*.341*e,.075*e,NOIX,BOIS)
        lanterne(self.o,p0,u,e,ton,BASALTE)
        self.g.eclairer(p0+v*.126-Y*.128,ton,5.972,1.228,.015)


def pan(o,q,u,v,w,h,co,mat=CHAUX):
    a,b=u*(w*.5),v*(h*.5)
    o.face([q-a-b,q+a-b,q+a+b,q-a+b],co,mat)


def bande(o,a,b,w,col,mat=BOIS,u=Y):
    i=u*w*.5
    o.face([a-i,b-i,b+i,a+i],col,mat)


def bourgeon(o,p,axe,cote,r,teinte=OR):
    """Amande de cuivre, nervure centrale en relief."""
    a=p-axe*r*.51
    b=p+axe*r*.65
    c=p+cote*r*.284
    d=p-cote*r*.284
    e=p+cote.cross(axe)*r*.142
    for i,j,t in ((a,c,1.),(c,b,1.21),(b,d,.84),(d,a,.73)):
        o.face([i,j,e],melange(teinte,t),LAITON)


def colonne(m,p,h,r,col=LIN):
    m.fut(p,p+Y*h,r,r*.733,col,GRÈS,8)
    for y,k,e,c in ((.172,1.37,.382,BASALTE),(.412,1.26,.162,MIEL),(.544,1.137,.076,OR),
                    (h-.478,.932,.116,OR),(h-.308,1.216,.233,col),(h-.099,1.536,.186,NOIX)):
        disque(m.o,p+Y*y,Y,r*k,e,c,LAITON if c==OR else GRÈS,8)


def fleche(o,p,r,h,col,facettes=8):
    """Toit à égout évasé, brisis, terrasson et épi."""
    pts=((0.,1.06,NOIX),(.037,1.061,col),(.166,.68,col),(.328,.556,col),(.912,.069,col))
    for (a,e,c),(b,f,_) in zip(pts,pts[1:]):
        o.fut(p+Y*h*a,p+Y*h*b,r*e,r*f,c,BOIS if c==NOIX else TUILE,facettes)
        if a:
            for i in range(facettes):
                u=radial(tau*i/facettes)
                if r>=3.:
                    o.poutre(p+u*r*e+Y*h*a,p+u*r*f+Y*h*b,.064,OR,CUIVRE)
                else:
                    bande(o,p+u*(r*e+.027)+Y*h*a,p+u*(r*f+.027)+Y*h*b,.053,OR,CUIVRE,-Y.cross(u))
    o.fut(p+Y*h*.895,p+Y*h,.062*r,.011*r,OR,LAITON,7)
    o.boule(p+Y*h*.941,(r*.078,)*3,OR,LAITON,8,4)


def couverture(o,c,q,u,w,l,h,col,croupe=.0):
    """Un faîtage, deux versants et des croupes de longueur indépendante."""
    v=u.cross(Y)
    f=q+Y*h
    w,l=w*.5,l*.5
    r=w-croupe
    o.poutre(f-u*(r+.138),f+u*(r+.138),.167,NOIX,BOIS)
    for s in (-1,1):
        a,b=q+v*l*s,f+u*r*s
        pts=[a-u*w,f-u*r,f+u*r,a+u*w]
        cote=[q+u*s*w-v*l,b,q+u*s*w+v*l]
        if s>0:pts.reverse()
        if s<0:cote.reverse()
        o.face(pts,col,TUILE)
        o.face(cote,col if croupe else LIN,TUILE if croupe else CHAUX)
        if c is not None:
            c.face(pts,LIN,PLEIN)
            c.face(cote,LIN,PLEIN)
        o.face([x-Y*.151 for x in reversed(pts)],NOIX,BOIS)
        o.poutre(a-u*w,a+u*w,.158,VEINE,BOIS)
        for t in (-1,1):
            o.poutre(q+u*s*w+v*l*t,b,.134,VEINE,BOIS)
