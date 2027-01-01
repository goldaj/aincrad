"""Tours à colimaçons. Maçonneries d'après les contours issus de dunes_plan."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from itertools import pairwise
from fabrique_blender import (
    BLOC, CUIVRE, FER, LAITON, LAMPE, OR, X, Y, Z, anneau, ceil, cintre, disque, equerre,
    json, pi, radial, tau, ÉMAIL,
)
from granit_blender import q, cap
from tours_blender import Tour, chiffre, dalle, exporter
from dunes_plan import registre
from dunes_parures import banque, decoration, decoupe, reserve, embleme, NUIT, BLEU, ETAIN, JAUNE

# Hauteurs libres de la coupe d'atelier. La trémie montant au sas est indépendante.
VOUTE=(5.88,5.19,5.28,6.51,5.44,6.84,5.74,6.11,7.23,16.3)


def rosier(o,origine,rayon,ton):
    """Rose des sables inscrite dans le sol. Le point nord est plus long."""
    centre=origine+Y*.018
    for i in range(10):
        a=tau*i/10-pi/2
        u=radial(a)
        v=u.cross(Y)
        longueur=rayon*(.997 if not i else 1.13) if i%2==0 else .515*rayon
        pieds=centre+u*(rayon*.139)
        pointe=centre+u*longueur
        milieu=centre+u*(rayon*.341)
        for s in (-1,1):
            t=milieu+v*(.077*s*rayon)
            dalle(o,[pieds,pointe,t],ton if s==1 else ETAIN,LAITON)
    anneau(o,centre,X,Z,rayon*.797,.013,ton,LAITON,40)
    disque(o,centre,Y,.113*rayon,.012,NUIT,ÉMAIL,10)


class Salle(Tour):
    tons=(NUIT,BLEU,ETAIN,JAUNE)
    def __init__(self,b):
        super().__init__(b)
        self.h=VOUTE[self.n-1]

        self.retombee_externe=self.n==9
        self.entree_radiale=self.n in (1,4,6,7)
        self.destination=7 if self.n==10 else self.n+1
        self.parements=self.n!=10

    def decoupe(self,a,b,couleur):
        return self.n==3 and decoupe(self,a,b,couleur)

    def portique(self,x,z):
        return not (self.n==3 and abs(x-7.)<.1 and 3.84<z<7.8)

    def parement(self,a,b):
        u=(b-a).normalized()
        v=u.cross(Y)
        longueur=(b-a).length
        p=(a+b)*.5
        t=cap(u)
        if longueur>.138:
            self.pose("Plinthe"+str((self.n-1)//3),p,t,(longueur,1.,1.))
        if longueur>.5:
            self.pose("Frise"+str(self.n%2),p+Y*self.h,t,(longueur,1.,1.))
        if longueur<1.88:
            return
        div=ceil(longueur/4.628)
        for i in range(div):
            m=a+u*(longueur*(i+.5)/div)
            if i:
                self.pose("Nervure"+str(self.n%2),m-u*(longueur*.5/div),t,(1.,self.h/5.,1.))
            if reserve(self.n,m) or (m-self.depart).length<1.891 or (m-self.fin).length<2.78:
                continue
            if all((e-m).length_squared>27.33 for e in self.lampes):
                self.pose("Veilleuse"+str(self.n),m+Y*2.013,t)
                self.feu(m+Y*2.146+v*.913,self.lueur,5.937,1.51)
                self.lampes.append(m)
            elif self.r.random()<.473:
                self.pose("Tablette"+str(self.r.randrange(4)),m+Y*.712,t)

    def acces(self,p,v,n,haut=False):
        o,c=self.s,self.c
        u=Y.cross(v)
        axes=equerre(u)
        c.bloc(p+Y*1.255,(1.937,2.513,.199),NUIT,FER,axes)
        o.bloc(p+Y*1.256,(2.044,2.53,.177),NUIT,BLOC,axes)
        for s in (-1,1):
            a=p+Y*1.17+u*(s*.444)
            o.taille_douce(a+v*.091,(.866,2.356,.159),self.metal,CUIVRE,axes)
            o.bloc(a+v*.188,(.717,2.036,.042),BLEU,ÉMAIL,axes)
            for x in (-.287,.287):
                o.bloc(a+v*.216+u*x,(.037,1.988,.032),OR,LAITON,axes)
            for y in (.238,.529,1.838,2.115):
                o.bloc(p+v*.231+u*(s*.467)+Y*y,(.726,.041,.039),self.metal,LAITON,axes)
            b=p+u*(s*.997)+v*.057
            o.taille_douce(b+Y*1.216,(.218,2.446,.396),self.pierre,BLOC,axes)
            for y in (.145,2.274):
                o.bloc(b+Y*y,(.324,.286,.477),self.metal,FER,axes)
            o.fut(b+v*.202+Y*.39,b+v*.202+Y*2.124,.016,.018,self.lueur,LAMPE,7)
        o.bloc(p+Y*2.631,(2.284,.616,.411),NUIT,BLOC,axes)
        o.bloc(p+Y*2.968,(2.418,.089,.51),self.metal,LAITON,axes)
        chiffre(o,p+Y*2.635+v*.241,u,n,self.lueur)
        embleme(o,self.n,p+Y*1.198+v*.259,u,.518,self.metal,self.lueur)
        if not haut:
            for i in range(2):
                cintre(o,p+Y*2.901-v*.073,u,v,.924+.177*i,.585+.177*i,.119,.265,
                       self.pierre if i else self.metal,BLOC if i else LAITON,11,claveaux=True,cle=.046)

    def courant(self):
        d=self.d
        self.acces(self.depart-q(d["regard_bas"])*.942,q(d["regard_bas"]),self.n)
        self.feu(self.depart+Y*2.252,self.lueur,6.461,1.863)
        rosier(self.s,self.depart,.652,self.metal)
        if self.n==10:
            return
        voie=d["axe"][:d["spirale"]["debut"]+1]
        for a,b in pairwise(voie):
            p,r=q(a),q(b)
            longueur=(r-p).length
            u=(r-p).normalized()
            v=u.cross(Y)
            if longueur<3.51:
                continue
            for i in range(ceil(longueur/6.226)):
                m=p+(r-p)*((i+.5)/ceil(longueur/6.226))
                if (m-self.fin).length>2.66:
                    self.pose("Sillage",m,cap(v),.733)
            for s in (-1,1):
                self.s.poutre(p+v*(.823*s)+Y*.007+u*.785,
                              r+v*(.823*s)+Y*.007-u*.785,.013,self.metal,LAITON,.033)


def main():
    args=sys.argv[sys.argv.index("--")+1:]
    sortie=Path(args[0])
    plans=json.loads(Path(args[1]).read_text(encoding="utf-8"))
    exporter(sortie,plans,"TourDunes","dunes",banque,Salle,decoration,registre,(3360.,-2720.,62.),105.)


if __name__=="__main__":
    main()
