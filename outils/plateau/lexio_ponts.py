"""Les deux chemins du vent et la traversée de la forêt du 007."""
from math import cos, sin, pi, tau
from itertools import pairwise
import json

from fabrique_blender import (
    BLOC, BOIS, CUIVRE, FER, GRÈS, LAITON, PLEIN, TRONC, Y, ÉMAIL,
    Fabrique, anneau, disque, feuille, lanterne, melange, point)
from lexio_ponts_plan import Travee

IVOIRE, CHÊNE, OR, FERME = "eed3ac", "805034", "e4ab58", "2f3941"
RIVES = (-1,1)
PALETTES = (
    ("bd7753","864633","e7c194","2d768b","ac4c29"),
    ("bdc5c6","6f7882","e1dcc5","2a746a","577d8e"),
    ("a77846","583726","e0b370","73852f","578884"),
)


class Ouvrage:
    def __init__(self,g,t,i):
        self.g,self.t,self.i = g,t,i
        self.cle = "pont_lexio_"+t.cle
        self.clair,self.ombre,self.craie,self.vernis,self.laque = PALETTES[i]
        self.o = g.lot(self.cle,("PontDuCouchant","RochesDuTorrent","BerceauDesRamures")[i])
        self.d = g.lot(self.cle,"ProcheClousEtIncrustations"+t.cle)
        self.c = g.contact(self.cle,"Tablier"+t.cle)
        self.mat = BOIS if i==2 else GRÈS
        self.r = t.r

    def p(self,s,x=0.,h=0.):
        return point(*self.t.section(s,x,h))

    def axes(self,s):
        u=(self.p(s+.1)-self.p(s-.1))
        u.y=0.
        u.normalize()
        return u,Y,u.cross(Y)

    def planches(self):
        # Profils orientés dans le même ordre de part et d'autre du joint.
        t,o,c,d,r = self.t,self.o,self.c,self.d,self.r
        pas = (.916,1.27,.316)[self.i]
        for j,(a,b) in enumerate(pairwise(t.sections(pas))):
            def face(lot,x,z,h,ton,mat=PLEIN):
                q=[self.p(s,k,h) for s,k in [(a,x),(a,z),(b,z),(b,x)]]
                lot.face(q,ton,mat,[(a,x),(a,z),(b,z),(b,x)])
            face(c,-r,r,0.,IVOIRE)
            face(o,r,-r,-.454,self.ombre,self.mat)
            lim=(-r,-r+.498,-r+.568,r-.568,r-.498,r)
            for k,(g,h) in enumerate(pairwise(lim)):
                ton=[self.craie,self.vernis,self.clair,self.vernis,self.craie][k]
                if k==2 and self.i!=2:
                    n=7 if self.i==0 else 5
                    for m in range(n):
                        x,z=g+(h-g)*m/n,g+(h-g)*(m+1)/n
                        face(o,x,z,0.,melange(ton,self.g.r.uniform(.898,1.092)),self.mat)
                else:
                    face(o,g,h,0.,melange(ton,self.g.r.uniform(.884,1.112)),self.mat)
            for sens in RIVES:
                x=r*sens
                bord=[self.p(a,x),self.p(b,x),self.p(b,x,-.454),self.p(a,x,-.454)]
                o.face(bord if sens<0 else bord[::-1],self.ombre,BLOC)
                o.poutre(self.p(a,x,-.394),self.p(b,x,-.394),.157,self.craie,self.mat)
                if self.i==2 and sens>0:
                    d.poutre(self.p(a,-r+.221,.003),self.p(a,r-.221,.003),.011,CHÊNE,TRONC)
                    for rive in RIVES:
                        disque(d,self.p(a,rive*(r-.384),.014),Y,.037,.026,FERME,FER,6)
            if self.i!=2:
                d.poutre(self.p(a,-r+.57,.003),self.p(a,r-.57,.003),.014,self.ombre,BLOC)

    def piles(self):
        o,t,c,d,r=self.o,self.t,self.c,self.d,self.r
        pas=t.longueur/t.n
        for i in range(t.n+1):
            s=i*pas
            u,_,v=self.axes(s)
            for sens in RIVES:
                p=self.p(s,(r-.63)*sens,-.431)
                q=p-Y*(p.y+.683)
                if self.i==2:
                    for m in (-.351,.351):
                        o.fut(q+u*m,p+u*m,.258,.21,CHÊNE,BOIS,10)
                    o.poutre(p-.99*u,p+.99*u,.296,self.clair,BOIS)
                    o.poutre(q+1.231*Y,p-2.27*u,.211,CHÊNE,BOIS)
                    o.poutre(q+1.231*Y,p+2.27*u,.211,CHÊNE,BOIS)
                    c.fut(q,p,.546,.501,IVOIRE,PLEIN,8)
                else:
                    o.fut(q,p,1.146,.84,self.ombre,BLOC,10)
                    c.fut(q,p,1.091,.817,IVOIRE,PLEIN,10)
                    for y,h,ray,col in ((1.16,.411,1.28,self.clair),(1.4,.138,1.18,self.craie),
                                        (p.y+.111,.327,1.075,self.clair),(p.y+.52,.16,1.112,self.craie)):
                        disque(o,q+Y*y,Y,ray,h,col,BLOC,10)
                        disque(d,q+Y*(y+.047),Y,ray+.024,.035,self.vernis,ÉMAIL,10)
                if i==t.n: continue
                x=sens*(r-.659)
                if self.i==2:
                    a=self.p(s,x,-.576)
                    b=self.p(s+pas,x,-.576)
                    o.poutre(a,b,.334,self.ombre,BOIS)
                    o.poutre(a-Y*1.078,b-Y*1.078,.202,self.clair,TRONC)
                    for j in range(6):
                        o.poutre(a.lerp(b,j/6)-Y*(j%2*1.078),a.lerp(b,(j+1)/6)-Y*((j+1)%2*1.078),.157,CHÊNE,BOIS)
                else:
                    # Laisser un vide réel sous la clef de chaque arc.
                    for j in range(19):
                        def arc(n):
                            a=n*pi/19.
                            return self.p(s+pas*.5*(1.-cos(a)),x,-.781-1.837*(1.-sin(a)))
                        a,b=arc(j),arc(j+1)
                        o.poutre(a,b,.632,self.craie if j%2==0 else self.clair,BLOC,.852)
                        if j not in (0,9,18):
                            h=arc(j+.5)
                            haut=self.p(s+pas*.5*(1.-cos((j+.5)*pi/19.)),x,-.447)
                            o.poutre(h,haut,.44,self.ombre,BLOC,.663)

    def rambarde(self):
        o,c,d,t,r=self.o,self.c,self.d,self.t,self.r
        for sens in RIVES:
            x=(r-.14)*sens
            for i in range(t.rythme+1):
                s=i*t.pas
                p=self.p(s,x)
                u,_,v=self.axes(s)
                h=(1.299,1.02,1.353)[self.i]
                mat=self.mat
                if i<t.rythme:
                    q=self.p(s+t.pas,x)
                    c.face([p-Y*.29,q-Y*.29,q+Y*h,p+Y*h],IVOIRE)
                    o.poutre(p+Y*.114,q+Y*.114,.231,self.ombre,mat)
                    o.poutre(p+Y*h,q+Y*h,.154,self.clair,mat)
                    d.poutre(p+Y*(h+.068),q+Y*(h+.068),.039,OR,LAITON)
                    for j in range(4):
                        k=(j+.5)/4
                        a=p.lerp(q,k)
                        b=a+Y*h
                        if self.i==1:
                            o.fut(a+Y*.183,a+Y*.56,.091,.143,self.craie,BLOC,8)
                            o.fut(a+Y*.56,b-Y*.03,.143,.082,self.craie,BLOC,8)
                            disque(d,a+Y*.572,Y,.156,.06,self.vernis,ÉMAIL,8)
                        else:
                            o.poutre(a,b,.061,self.ombre,BOIS)
                            for sign in RIVES:
                                milieu=a+Y*(h*.52)+v*.057
                                d.poutre(milieu+u*.247,milieu+Y*(sign*.316),.035,self.vernis,ÉMAIL)
                                d.poutre(milieu-u*.247,milieu+Y*(sign*.316),.035,self.vernis,ÉMAIL)
                            disque(d,milieu,v,.08,.043,OR,LAITON,8)
                for hauteur,largeur,ton in ((.28,.352,self.ombre),(h-.12,.239,self.clair),(h+.16,.327,self.vernis)):
                    bas=.0 if hauteur==.28 else (.28 if largeur==.239 else h-.12)
                    o.bloc(p+Y*((bas+hauteur)*.5),(.98*largeur,hauteur-bas,largeur),ton,mat,(u,Y,v))
                for dec in (.299,h+.185):
                    o.bloc(p+Y*dec,(.334,.041,.356),OR,LAITON,(u,Y,v))
                if i in (0,t.rythme) or i%5==1:
                    hauteur=2.63 if self.i!=1 else 2.26
                    tete=p+Y*hauteur
                    o.fut(p+Y*h,tete,.108,.073,self.ombre,BOIS,10)
                    o.boule(tete,(.146,.212,.146),OR,LAITON,9,6)
                    o.poutre(tete-Y*.197,tete-Y*.197-v*sens*.58,.088,FERME,FER)
                    lampe=tete-Y*.61-v*sens*.461
                    lanterne(o,lampe,u,.805,"ffd586")
                    if i%10==1 or i==t.rythme:
                        self.g.eclairer(lampe-v*sens*.33,"ffba65",5.5,1.45,.065)
                if self.i==0 and i%2==0:
                    # Cornes d’amarrage en cuivre martelé, du côté de la mer.
                    base=p+Y*1.52+v*sens*.158
                    o.courbe([base+Y*(.41*k/8)+v*sens*(.368*sin(k*pi/16)) for k in range(9)],
                             [.127-.009*j for j in range(9)],self.laque,CUIVRE,8)
                if self.i==1 and i%3==0:
                    q=p+Y*(h+.533)
                    anneau(o,q,u,Y,.326,.047,self.vernis,ÉMAIL,16)
                    for k in range(6):
                        a=k*tau/6
                        d.poutre(q,q+(u*cos(a)+Y*sin(a))*.315,.036,OR,LAITON)

    def berceau(self):
        t,o,c,d,r=self.t,self.o,self.c,self.d,self.r
        def couronne(s,a):
            return self.p(s,(r-.07)*cos(a),1.213+3.68*sin(a))
        for i in range(2,t.rythme,2):
            s=i*t.pas
            ligne=[couronne(s,j*pi/24) for j in range(25)]
            o.courbe(ligne,.132,CHÊNE,BOIS,8)
            c.courbe(ligne,.127,CHÊNE,PLEIN,6)
            for j in range(1,12):
                a=j*pi/12
                p=couronne(s,a)
                u,_,v=self.axes(s)
                disque(o,p,Y*cos(a)-v*sin(a),.154,.093,OR,LAITON,8)
                if i<t.rythme-2:
                    q=couronne(s+t.pas*2,a)
                    o.poutre(p,q,.091,self.ombre,TRONC)
                    for k in range(11):
                        centre=p.lerp(q,(k+.5)/11)
                        w=v*sin(a)-Y*cos(a)
                        feuille(d,centre,w*(.25*(-1)**k)-Y*.14,u*.134,melange("94ac48",self.g.r.uniform(.654,1.23)))
                        if (j*5+i+k)%4==0:
                            d.courbe([centre,centre-Y*.45+u*.136,centre-Y*.766],.018,"78864d",TRONC,5)
                            for n in range(6):
                                y=centre-Y*(.38+.086*n)+u*(.127-.021*n)
                                d.boule(y,(.165-n*.018,.082,.141-n*.017),"bb9bc1",ÉMAIL,6,4)

    def livrer(self):
        self.planches()
        self.piles()
        self.rambarde()
        if self.i==2:
            self.berceau()
        self.g.ajouter(self.cle,self.o,self.d,self.c)


def construire(racine,nom="PontsLexio"):
    d=json.loads((racine/"jeu/monde/lexio.json").read_bytes())
    g=Fabrique(nom,"lexio",racine)
    for i in range(3):
        Ouvrage(g,Travee(d,i),i).livrer()
    g.finir(point(-1050.,3.8,3490.),58.)
