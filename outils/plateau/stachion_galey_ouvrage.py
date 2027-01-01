"""Pierres, travées, volées et plafonds pour les logis de Galey.

Repère du château en mètres autour du tronc, y depuis le pavage.
Les fonctions à argument « p » travaillent en coordonnées de jeu.
"""
from math import cos, sin, tau, pi, sqrt, radians  # noqa: F401
from random import Random

from fabrique_blender import (  # noqa: F401
    Fabrique, point, X, Y, Z, equerre, radial, pale, disque, anneau, melange, cintre,
    lanterne, cable, feuille, PLEIN, BOIS, FER, LAITON, ÉMAIL, ÉTOFFE, GRÈS, TERRE, TRONC,
    TOILE, FRUIT, CUIVRE, ROC, VITRE, LAMPE,
)
from gradins_blender import gradins

X0, Y0, Z0 = -2570., 32.12, -3680.
GRES, CRAIE, ROSE, TERRE_CUITE = "ad624c", "edc899", "cb8366", "a34334"
FERME, NOYER, CHENE, OR = "382636", "562c29", "8e4835", "f7bb60"
BRUN, BRIQUE, OCRE, CENDRE = "773932", "aa4f38", "ba7248", "705156"
ROUGE, LAPIS, EAU, LIN = "942733", "24445d", "419d99", "f6e1bb"
CUIVRE_VIEUX = "a85f42"
FLAMME, BLEU, NUIT, TUILE = "ffb554", "609cb6", "222948", "3e585e"


def P(x=0., y=0., z=0.):
    return point(X0 + x, Y0 + y, Z0 + z)


def orientation(angle):
    u = X*cos(angle) + Z*sin(angle)
    return u, Y.cross(u)


def autour(angle, rayon, h):
    return P() + orientation(angle)[1]*rayon + Y*h


class Lot:
    def __init__(self, g, cle, nom):
        self.g, self.cle = g, "galey_" + cle
        self.o = g.lot(self.cle, "Galey" + nom)
        self.d = g.lot(self.cle, "ProcheGaley" + nom)
        self.c = g.contact(self.cle, "Galey" + nom)
        self.r = Random(sum((i+1)*ord(v) for i,v in enumerate(cle))+62341)

    def ajouter(self, *annexes):
        self.g.ajouter(self.cle, self.o, self.d, self.c, *annexes)

    def bloc(self, p, taille, ton=GRES, mat=GRÈS, u=X):
        self.o.bloc(p, taille, ton, mat, equerre(u))
        self.c.bloc(p, taille, ton, PLEIN, equerre(u))

    def face(self, points, ton=GRES, mat=GRÈS):
        self.o.face(points, ton, mat)
        self.c.face(points, ton, PLEIN)

    def fut(self, a, b, r0, r1, ton=GRES, mat=GRÈS, n=12):
        self.o.fut(a,b,r0,r1,ton,mat,n)
        self.c.fut(a,b,r0,r1,ton,PLEIN,n)

    def salle(self, x0, x1, z0, z1, h, ep=.32, ton=ROSE, ouvertures=()):
        """Plancher découpé autour de trémies sans croiser leurs contacts."""
        xs = sorted({x0,x1} | {x for a,b,_,_ in ouvertures for x in (a,b)})
        for a,b in zip(xs,xs[1:]):
            bas = z0
            for c,d in sorted((c,d) for m,n,c,d in ouvertures if a<n and b>m) + [(z1,z1)]:
                if c>bas:
                    self.bloc(P((a+b)/2,h-ep/2,(c+bas)/2),(b-a,ep,c-bas),ton)
                bas=d

    def paroi(self, p, u, l, h, ep=.56, baies=(), ton=GRES):
        """p au pied du mur. Ouvertures triées selon leur axe local."""
        x=-l/2
        for axe, w, bas, haut in sorted(baies) + [(l/2,0.,0.,h)]:
            if x > axe-w/2+.001 or haut > h+.001:
                raise ValueError(f"Baies incompatibles vers {p}")
            for a,b,y,t in ((x,axe-w/2,0.,h),(axe-w/2,axe+w/2,0.,bas),(axe-w/2,axe+w/2,haut,h)):
                if b-a>.001 and t-y>.001:
                    self.bloc(p+u*((a+b)/2)+Y*((y+t)/2),(b-a,t-y,ep),ton,GRÈS,u)
            x=axe+w/2

    def lampe(self, p, u=X, e=1., ton=FLAMME, puissance=1.98, rayon=7.6):
        lanterne(self.o,p,u,e,ton,FERME)
        self.g.eclairer(p-Y*(.11*e),ton,rayon,puissance,.027)

    def applique(self, p, u=X, e=1.):
        v=u.cross(Y)
        self.o.bloc(p,(.256,.727,.129),FERME,FER,equerre(u))
        a=p+Y*.321
        b=a+v*.591
        self.o.poutre(a,b,.071,NOYER)
        self.d.poutre(p-Y*.157,b,.047,OR,LAITON)
        self.lampe(b-Y*(.271*e),u,e)

    def poteau(self, p, h, r=.382, ton=ROSE, n=10):
        self.c.fut(p,p+Y*h,r*1.14,r*1.03,ton,PLEIN,n)
        for y,t,a,b,c,m in ((0.,.287,1.42,1.42,BRUN,GRÈS),(.287,.254,1.31,1.,CRAIE,GRÈS),
                            (.54,h-1.11,1.,.823,ton,GRÈS),(h-.57,.193,.911,1.191,OR,LAITON),
                            (h-.377,.279,1.09,1.442,CRAIE,GRÈS),(h-.098,.123,1.463,1.463,BRUN,GRÈS)):
            self.o.fut(p+Y*y,p+Y*(y+t),r*a,r*b,c,m,n)
        for y in (.653,h-.682):
            disque(self.d,p+Y*y,Y,r*1.069,.085,OR,LAITON,n)

    def garde(self,a,b,h=1.08,e=.259,ton=ROSE):
        u=(b-a).normalized()
        p=(a+b)/2
        self.bloc(p+Y*h*.5,((b-a).length,h,e),ton,GRÈS,u)
        self.o.bloc(p+Y*h,((b-a).length+.021,.124,e+.147),CRAIE,GRÈS,equerre(u))

    def vol(self, a, b, l, main=True, joues=False):
        gradins(self.o,self.c,[a,b],l,teinte=ROSE,socle=BRUN,nez=CRAIE,
                bas=None,bord=.129,revers=False)
        v=(b-a).cross(Y).normalized()
        for s in (-1,1):
            t,q = a+v*(s*(l*.5-.088)),b+v*(s*(l*.5-.088))
            if main:
                self.o.poutre(t+Y*.981,q+Y*.981,.091,OR,LAITON)
                n=round((b-a).length/2.176)
                for i in range(n+1):
                    r=t.lerp(q,i/n)
                    self.o.poutre(r-Y*.109,r+Y*.99,.074,FERME,FER)
            if joues:
                self.c.face([t,q,q+Y*1.067,t+Y*1.067],BRUN)
                self.o.poutre(t+Y*.286,q+Y*.286,.568,BRUN,GRÈS,.19)
            self.c.face([q,t,t-Y*.437,q-Y*.437],BRUN)
        self.c.face([a-v*l*.5-Y*.444,b-v*l*.5-Y*.444,b+v*l*.5-Y*.444,a+v*l*.5-Y*.444],BRUN)


def bati(o,p,u,l,h,col=CRAIE,ep=.142,prof=.168,mat=GRÈS):
    for s in (-1,1):
        o.bloc(p+u*((l-ep)*.5*s),(ep,h,prof),col,mat,equerre(u))
        o.bloc(p+Y*((h-ep)*.5*s),(l-2*ep,ep,prof),col,mat,equerre(u))


def losange(o,p,u,l,h,col=OR,ep=.063,mat=LAITON):
    coins=(p-u*l,p+Y*h,p+u*l,p-Y*h)
    for a,b in zip(coins,coins[1:]+coins[:1]):
        o.poutre(a,b,ep,col,mat)


def treillis(o,p,u,l,h,n=5,col=NOYER,ep=.037):
    """Deux familles de diagonales découpées sur le tableau de la fenêtre."""
    for s in (-1,1):
        for i in range(-n+1,n):
            a,b=max(-.5,-.5-i/n),min(.5,.5-i/n)
            o.poutre(p+u*(l*a)+Y*(h*s*(a+i/n)),p+u*(l*b)+Y*(h*s*(b+i/n)),ep,col,BOIS)


def fenetre(lot,p,u,l,h,k):
    v=u.cross(Y)
    o,d=lot.o,lot.d
    bati(o,p+v*.123,u,l+.238,h+.169,ROSE,.124,.236)
    pale(o,p+v*.043,u,Y,l,h,("3e4c59","bf784e","965444","273748")[k%4],VITRE)
    for y in (-1,1):
        o.bloc(p+Y*(y*h*.5)+v*.188,(l+.438,.182,.374),CRAIE,GRÈS,equerre(u))
    o.bloc(p+v*.168,(.089,h,.121),NOYER,BOIS,equerre(u))
    if k%3==0:
        treillis(d,p+v*.166,u,l,h,4,OR,.028)
    else:
        d.bloc(p+v*.144+Y*(h*.176),(l,.078,.115),OR,LAITON,equerre(u))
    if k%4==1:
        losange(d,p+Y*(h*.5+.272)+v*.119,u,.258,.205)


def ornement(lot,p,u,l,h):
    v=u.cross(Y)
    for s in (-1,1):
        t=p+u*(s*(l*.5+.152))
        lot.o.bloc(t+Y*(h*.5)+v*.127,(.32,h,.459),CRAIE,GRÈS,equerre(u))
        for y in (.31,h-.304):
            lot.o.bloc(t+Y*y+v*.141,(.478,.344,.482),BRUN,GRÈS,equerre(u))
    lot.o.bloc(p+Y*(h+.164)+v*.121,(l+.806,.362,.49),ROSE,GRÈS,equerre(u))
    for j in range(-2,3):
        q=p+u*(j*.367)+Y*(h+.18)+v*.394
        disque(lot.d,q,v,.122,.102,OR,LAITON,4)


def tour(lot,p,r,h,ton=GRES,n=12):
    """Tour pleine. Les bandeaux et les vues reprennent les mêmes rayons."""
    lot.fut(p,p+Y*h,r*1.091,r,ton,GRÈS,n)
    for y,e,k in ((.312,.672,1.121),(h*.53,.371,1.076),(h-1.29,.498,1.092),
                  (h-.616,.213,1.144),(h-.226,.471,1.188)):
        disque(lot.o,p+Y*y,Y,r*k,e,BRUN if e<.45 else ROSE,GRÈS,n)
    for j in range(n):
        v=radial(tau*(j+.5)/n)
        u=Y.cross(v)
        q=p+v*(r*1.064)
        if j%2==0:
            lot.o.bloc(q+Y*(h*.69),(.453,2.184,.21),NUIT,FER,equerre(u))
            bati(lot.d,q+Y*(h*.69)+v*.101,u,.641,2.381,CRAIE,.116,.14)
        lot.bloc(p+v*r*.949+Y*(h+.486),(r*.297,.972,.827),ROSE,GRÈS,u)
        lot.o.bloc(p+v*r*.949+Y*(h+.996),(r*.337,.131,.943),CRAIE,GRÈS,equerre(u))
