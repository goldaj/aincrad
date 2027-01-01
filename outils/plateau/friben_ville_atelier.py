"""Volumes annulaires, épaules de trémie et fil de marche dans le repère du jeu."""
# ruff: noqa: F403,F405,F401
from lexio_casino_ouvrage import *
from friben_ville_plan import *
from gradins_blender import gradins

PALE,CALCAIRE,TENDRE,SOMBRE="caa17b","cbb7a3","aa8270","553d43"
SILEX,SCHISTE,PIERRE,MERISIER="514247","715758","8f7060","793b27"
FER_FONCE="29313c"
MARCHE="bba58c"
COEURS=(SILEX,PIERRE,SCHISTE,TENDRE,SOMBRE)
TEINTES=("835450","715547","667467","9d7657","877274","665662","796151")


class Lot(Ouvrage):
    def __init__(self,g,cle,nom):
        self.g,self.cle=g,"friben_"+cle
        self.o=g.lot(self.cle,"Friben"+nom)
        self.d=g.lot(self.cle,"ProcheFriben"+nom)
        self.c=g.contact(self.cle,"Friben"+nom)
        self.r=Random(8924+sum((j+7)*ord(v) for j,v in enumerate(cle)))

    def feu(self,p,u,e=1.,force=1.18,ton=AMB):
        v=u.cross(Y)
        q=p+v*.247*e
        o=self.o
        o.poutre(p-Y*.295*e,q,.051*e,FER_FONCE,FER)
        disque(o,q,Y,.125*e,.332*e,ton,LAMPE,6)
        for t in (q-Y*.195*e,q+Y*.195*e):
            disque(o,t,Y,.144*e,.071*e,BRONZE,LAITON,6)
        if force:
            self.g.eclairer(q+v*.167,ton,5.972,force,.011)


def V(x,h,z):
    return P(X0+x,h,Z0+z)


def direction(a):
    return radial(radians(a))


def rayon(r,a,h):
    return P(*point(r,a,h))


def anneaux(r,a,b,n,h):
    return [rayon(r,a+(b-a)*t/n,h) for t in range(n+1)]


def ruban_sol(m,bas,haut,a,b,h,col=MARCHE,ep=.219,pas=4.,*,rive_externe=True):
    """Tranche de dalle annulaire. Les coupes restent libres jusqu'à l'intrados."""
    n=ceil((b-a)/pas)
    for i in range(n):
        u=direction(a+(b-a)*i/n)
        v=direction(a+(b-a)*(i+1)/n)
        p=V(0.,h,0.)
        points=[p+u*bas,p+v*bas,p+v*haut,p+u*haut] if bas else [p,p+v*haut,p+u*haut]
        m.face(points,melange(col,1.+.037*sin(i*1.1)),GRÈS)
        if ep:
            m.face([q-Y*ep for q in reversed(points)],SCHISTE,ROC)
            if bas: m.face([p+u*bas,p+v*bas,p+v*bas-Y*ep,p+u*bas-Y*ep],PIERRE,ROC)
            if rive_externe:
                m.face([p+u*haut,p+v*haut,p+v*haut-Y*ep,p+u*haut-Y*ep],PIERRE,ROC)


def cloison(m,r,a,b,h,z,col=PIERRE,ep=.168,pas=8.):
    if b<=a+.001:return
    pts=anneaux(r,a,b,ceil((b-a)/pas),h)
    for p,q in zip(pts,pts[1:]):
        u=(q-p).normalized()
        m.bloc((p+q)*.5+Y*(z-h)*.5,((q-p).length+.057,z-h,ep),col,ROC,u)


def mur_droit(m,a,p,q,h,z,col=PIERRE,ep=.197):
    m.bloc(rayon((p+q)*.5,a,(h+z)*.5),(q-p,z-h,ep),col,ROC,direction(a))


def creux(debut,fin,passages):
    """Intervalles libres de découpe ou de porte."""
    a=debut
    for b,c in sorted(passages):
        if b>a and a<fin:
            yield a,min(b,fin)
        a=max(a,c)
    if a<fin: yield a,fin


def glissiere(m,p,q,h=.969):
    m.c.face([p,q,q+Y*h,p+Y*h],FER_FONCE)
    m.o.poutre(p+Y*h,q+Y*h,.089,MIEL,BOIS)
    m.o.poutre(p+Y*.19,q+Y*.19,.262,SILEX,GRÈS,.193)
    m.d.poutre(p,p+Y*(h+.034),.062,FER_FONCE,FER)


def courbe(m,ligne,l,usure=False):
    """Marches réelles sur un ruban lisse, en conservant les rayons des appuis."""
    o,d=m.o,m.d
    centre=V(0.,0.,0.)
    def paire(p):
        u=p-centre
        u.y=0.
        u.normalize()
        return p-u*l*.5,p+u*l*.5,u
    for j,(p,q) in enumerate(zip(ligne,ligne[1:])):
        p,q=P(*p),P(*q)
        i,e,u=paire(p)
        k,f,v=paire(q)
        y=Y*(q.y-p.y)*.5
        horaire=u.cross(v).y<0
        appui=[i,k,f,e] if horaire else [i,e,f,k]
        m.c.face(appui,TENDRE)
        m.face([b-Y*.276 for b in reversed(appui)],SILEX,ROC)
        plateau=[i+y,k-y,f-y,e+y]
        o.face(plateau if horaire else plateau[::-1],
               melange(MARCHE if usure else PIERRE,m.r.uniform(.911,1.128)),GRÈS)
        front=[k-y,f-y,f+y,k+y]
        o.face(front[::-1] if horaire==(q.y>p.y) else front,SILEX,ROC)
        o.poutre(k-y,f-y,.032,TENDRE if usure else CALCAIRE,GRÈS,.051)
        if usure:
            d.poutre(k-y+Y*.004+v*.436,f-y+Y*.004-v*.436,.019,CREME,GRÈS,.031)
        for a,b,t in ((i,k,1.),(e,f,-1.)):
            joue=[a+y,b-y,b-Y*.276,a-Y*.276]
            m.face(joue[::-1] if horaire==(t>0.) else joue,SCHISTE,GRÈS)
            glissiere(m,a+u*.068*t,b+v*.068*t)
        if j%7==3:
            a=p+Y*.654+u*(l*.5-.065)
            disque(d,a,Y,.06,.118,OR,LAITON,7)
