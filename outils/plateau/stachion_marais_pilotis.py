"""Pontons et escaliers sur pieux. Un tracé, ses appuis et ses réservations.

Les passages ouvrent automatiquement les bords aux points d'arrivée et de
départ. Les raccords droits sont perpendiculaires au bord des paliers.
"""
from math import ceil
from random import Random

from fabrique_blender import (
    point as p,Y,radial,cable,melange,lanterne,disque,
    PLEIN,BOIS,FER,LAITON,CUIVRE,TRONC,MOUSSE,
)
from gradins_blender import gradins,parcours,balustrade


PIN,NOIX,MIEL,BLANC="896143","533b31","c78b4e","f0dbad"
OR,VERT,LAQUE,FERRE="cd9951","32837a","9f4b39","3a4949"


def ouvertures(territoire,lignes):
    xmin,xmax,zmin,zmax,y=territoire
    for i,(bas,haut,fixe) in enumerate(((xmin,xmax,zmin),(xmin,xmax,zmax),
                                        (zmin,zmax,xmin),(zmin,zmax,xmax))):
        deb=bas
        trouees=[]
        for largeur,pts in lignes:
            a=largeur*.5
            for fin,penultieme in ((pts[0],pts[1]),(pts[-1],pts[-2])):
                x,h,z=fin
                axe,valeur,k=(z,x,0) if i<2 else (x,z,2)
                if abs(h-y)>.0001 or abs(axe-fixe)>.0001 or not bas<valeur<haut:
                    continue
                if abs(penultieme[k]-valeur)>.0001:
                    raise ValueError(f"Raccord oblique en {fin}")
                trouees.append((valeur-a,valeur+a))
        for a,b in sorted(trouees):
            if a<deb-.001 or b>haut+.001:
                raise ValueError("Ouvertures de terrasse emboîtées ou hors champ")
            if a>deb+.03:yield i,deb,a,fixe
            deb=b
        if deb<haut-.03:yield i,deb,haut,fixe


class Pilotis:
    def __init__(self,g,sol,nom,plan,*,teinte=VERT,graine=605):
        self.g,self.sol=g,sol
        (x,z,a),self.terrasses,self.voies,self.rampes=plan
        self.cle="marais_"+nom.lower()
        self.o=g.lot(self.cle,"Digue"+nom)
        self.d=g.lot(self.cle,"ProcheDigue"+nom)
        self.c=g.contact(self.cle,"Digue"+nom)
        self.origine=p(x,0.,z)
        self.u=radial(a)
        self.v=self.u.cross(Y)
        self.teinte=teinte
        self.rng=Random(graine)
        self.poteaux=set()
        self.pieux=set()
        self.nb=0

    def q(self,x,y,z):
        return self.origine+self.u*x+Y*y+self.v*z

    def pieu(self,q,rayon=.166):
        cle=tuple(round(x,2) for x in q)
        haut=q-Y*.163
        if cle in self.pieux:return None
        self.pieux.add(cle)
        pied=q.copy()
        pied.y=self.sol.hauteur(q.x,q.z)-.698
        l=haut.y-pied.y
        if l<.767:return None
        self.o.fut(pied,haut,rayon*1.169,rayon,NOIX,TRONC,8,nuance=.168)
        self.c.fut(pied,haut,rayon*1.152,rayon,PIN,PLEIN,7)
        if pied.y<.56 and haut.y>.71:
            disque(self.d,pied+Y*(.527-pied.y),Y,rayon*1.211,.159,"69703e",MOUSSE,9)
        for y in (.22,.414):
            disque(self.d,haut-Y*y,Y,rayon*1.173,.066,OR if y<.3 else FERRE,FER,8)
        return pied

    def treteau(self,q,u,l):
        a,b=q-u*(l*.5-.234),q+u*(l*.5-.234)
        self.o.poutre(a-u*.351-Y*.316,b+u*.351-Y*.316,.252,NOIX,BOIS,.273)
        i,j=self.pieu(a),self.pieu(b)
        if i is not None and j is not None:
            e=min(a.y-i.y,b.y-j.y)-.876
            if e>1.41:
                v=u.cross(Y)
                for s in (-1,1):
                    self.o.poutre(a-Y*(.597 if s==1 else e)+v*s*.111,
                                  b-Y*(.597 if s==-1 else e)+v*s*.111,.127,PIN)
            if l>6.04:self.pieu(q)

    def rambarde(self,a,b):
        n=(b-a)
        n.y=0.
        if n.length<.05:return
        axe=n.normalized()
        v=Y.cross(axe)
        balustrade(self.o,self.c,[(a,v,axe),(b,v,axe)],0.,pierre=NOIX,metal=self.teinte,main=MIEL,
                   hauteur=1.023,rythme=2.611,colonnes=False,bornes=False)
        nb=ceil(n.length/2.917)
        for i in range(nb+1):
            t=a.lerp(b,i/nb)
            cle=tuple(round(x,2) for x in t)
            if cle not in self.poteaux:
                self.poteaux.add(cle)
                self.o.fut(t-Y*.253,t+Y*1.122,.096,.092,PIN,BOIS,6)
                disque(self.d,t+Y*.767,Y,.124,.119,self.teinte,CUIVRE,7)
                disque(self.d,t+Y*1.135,Y,.116,.084,OR,LAITON,7)
                if self.nb%8==0:
                    self.o.fut(t+Y*1.173,t+Y*1.814,.071,.061,NOIX,BOIS,6)
                    lanterne(self.d,t+Y*1.471,axe,.739,"ffd47d")
                    if self.nb%24==0:
                        self.g.eclairer(t+Y*1.521,"ffcb81",5.66,1.446)
                self.nb+=1
            if i==nb:continue
            t1=a.lerp(b,(i+1)/nb)
            if (i+self.nb)%3:
                cable(self.d,t+Y*.958,t1+Y*.958,.426,.022,BLANC,n=7)
            else:
                self.o.poutre(t+Y*.221,t1+Y*.947,.065,NOIX)
                self.o.poutre(t1+Y*.221,t+Y*.947,.067,NOIX)

    def tablier(self,a,u,b,v,largeur,*,contacts=True,seuil=False):
        r=largeur*.5
        pts=[a-u*r,b-v*r,b+v*r,a+u*r]
        if contacts:
            self.c.face(pts,NOIX)
            self.c.face([x-Y*.173 for x in reversed(pts)],NOIX)
        self.o.face([x-Y*.168 for x in reversed(pts)],NOIX,BOIS)
        for i,j in ((0,1),(2,3)):
            x,y=pts[i],pts[j]
            self.o.face([x,y,y-Y*.168,x-Y*.168],PIN,BOIS)
        nb=ceil((a-b).length/.324)
        for j in range(nb):
            x0,x1=(j+.008)/nb,(j+.992)/nb
            a0,b0=a.lerp(b,x0),a.lerp(b,x1)
            u0,v0=u.lerp(v,x0),u.lerp(v,x1)
            col=melange(MIEL if j%11==0 else PIN,self.rng.uniform(.867,1.247))
            self.o.face([a0-u0*r,b0-v0*r,b0+v0*r,a0+u0*r],col,BOIS)
            if j%3 or seuil:continue
            for s in (1,-1):
                q=a0.lerp(b0,.5)+u0.lerp(v0,.5)*(s*(r-.384))
                disque(self.d,q+Y*.008,Y,.024,.021,FERRE,FER,5)
        for i in (-1,1):
            q0,q1=a+u*(r-.074)*i,b+v*(r-.074)*i
            self.o.poutre(q0-Y*.06,q1-Y*.06,.146,NOIX,BOIS,.118)

    def voie(self,largeur,points,libre):
        trajet=list(parcours([self.q(*t) for t in points]))
        for i,((a,u,t),(b,v,w)) in enumerate(zip(trajet,trajet[1:])):
            pente=abs(a.y-b.y)/(a-b).length
            if pente>.038 and not libre:
                gradins(self.o,self.c,[a,b],largeur,teinte=MIEL,socle=NOIX,nez=OR,bas=None,
                        bord=.117,revers=True)
                self.c.face([a-u*largeur*.5-Y*.46,a+u*largeur*.5-Y*.46,
                             b+v*largeur*.5-Y*.46,b-v*largeur*.5-Y*.46],NOIX)
            else:
                self.tablier(a,u,b,v,largeur,seuil=libre)
            if libre:continue
            n=ceil((b-a).length/4.551)
            for k in range(n):
                self.treteau(a.lerp(b,(k+.377)/n),u.lerp(v,(k+.377)/n).normalized(),largeur)
            for s in (-1,1):
                self.rambarde(a+u*(largeur*.5*s),b+v*(largeur*.5*s))

    def fabriquer(self):
        for i,(l,trace) in enumerate(self.voies):
            self.voie(l,trace,i in self.rampes)
        for t in self.terrasses:
            x,b,z,e,y=t
            self.tablier(self.q((x+b)*.5,y,z),self.u,self.q((x+b)*.5,y,e),self.u,b-x)
            n=ceil((e-z)/4.21)
            for i in range(n+1):
                s=z+.461+(e-z-.922)*i/n
                self.treteau(self.q((x+b)*.5,y,s),self.u,b-x)
            for i,a0,b0,fx in ouvertures(t,self.voies):
                if i<2:
                    self.rambarde(self.q(a0,y,fx),self.q(b0,y,fx))
                else:
                    self.rambarde(self.q(fx,y,a0),self.q(fx,y,b0))
        return self

    def livrer(self):
        self.g.ajouter(self.cle,self.o,self.d,self.c)
