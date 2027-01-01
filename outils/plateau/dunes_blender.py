"""Tours à colimaçons. Maçonneries d'après les contours issus de dunes_plan."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from itertools import pairwise
from fabrique_blender import (
    BLOC, CHAUX, CUIVRE, FER, GRÈS, LAITON, LAMPE, OR, X, Y, Z, anneau, ceil, cintre, disque, equerre,
    json, livrer, melange, pi, point, preparer, radial, tau, ÉMAIL,
)
from ensembles_blender import SCENES
from granit_blender import Galerie, q, cap
from dunes_plan import registre
from dunes_parures import banque, decoration, decoupe, reserve, embleme, NUIT, BLEU, ETAIN, JAUNE

# Hauteurs libres de la coupe d'atelier. La trémie montant au sas est indépendante.
VOUTE=(5.88,5.19,5.28,6.51,5.44,6.84,5.74,6.11,7.23,16.3)


def chiffre(o,p,u,num,teinte):
    """Cartouches du 001. Les deux jambages du V partagent un seul empattement."""
    roman=("","I","II","III","IV","V","VI","VII","VIII","IX","X")[num]
    for j,c in enumerate(roman):
        a=p+u*.425*(j-(len(roman)-1)*.5)
        for s in (0,) if c=="I" else (-1,1):
            t=a+u*(s*.146)+Y*.239
            b=a-(u*(s*.146) if c=="X" else u*0)-Y*.239
            o.poutre(t,b,.061,teinte,LAMPE)
            for x in (t,) if c=="V" and s==1 else (t,b):
                o.poutre(x-u*.056,x+u*.056,.037,teinte,LAITON)


def dalle(lot,pts,teinte,mat=BLOC,sens=1):
    if (pts[1]-pts[0]).cross(pts[-1]-pts[0]).y*sens<0:
        pts=pts[::-1]
    lot.face(pts,teinte,mat)


def paroi(lot,a,b,bas,haut,ton,mat=CHAUX):
    lot.face([a+Y*bas,b+Y*bas,b+Y*haut,a+Y*haut],ton,mat)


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


class Salle(Galerie):
    def __init__(self,b):
        super().__init__(b)
        self.h=VOUTE[self.n-1]

    def coque(self):
        for cle,h,ton,sens in (("sol",0.,self.pierre,1),("plafond",self.h,melange(self.pierre,.648),-1)):
            for points in self.b[cle]:
                dalle(self.base,[q(p,h) for p in points],ton,BLOC,sens)
        for boucle in self.b["limites"]:
            for debut,fin in pairwise(boucle):
                a,b=q(debut),q(fin)
                if (b-a).length<.001:
                    continue
                couleur=melange(self.pierre,self.r.uniform(.862,1.103))
                if self.n==3 and decoupe(self,a,b,couleur):
                    continue
                paroi(self.base,a,b,0.,self.h,couleur)
                if self.n!=10:
                    self.parement(a,b)
        for x,z,angle,l in self.b["arcs"]:
            if self.n==3 and abs(x-7.)<.1 and 3.84<z<7.8:
                continue  # La baie doit rester lisible depuis toute la salle.
            u=radial(angle)
            p=point(x,0,z)
            self.pose("Portique"+str(self.n),p,angle,(l/3.,1.,1.))
            for s in (-1,1):
                self.c.bloc(p+u*(s*l*.458)+Y*1.382,(l*.082,2.786,.436),NUIT,FER,equerre(u))

    def parement(self,a,b):
        u=(b-a).normalized()
        v=u.cross(Y)
        l=(b-a).length
        p=(a+b)*.5
        t=cap(u)
        if l>.138:
            self.pose("Plinthe"+str((self.n-1)//3),p,t,(l,1.,1.))
        if l>.5:
            self.pose("Frise"+str(self.n%2),p+Y*self.h,t,(l,1.,1.))
        if l<1.88:
            return
        div=ceil(l/4.628)
        for i in range(div):
            m=a+u*(l*(i+.5)/div)
            if i:
                self.pose("Nervure"+str(self.n%2),m-u*(l*.5/div),t,(1.,self.h/5.,1.))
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
            l=(r-p).length
            u=(r-p).normalized()
            v=u.cross(Y)
            if l<3.51:
                continue
            for i in range(ceil(l/6.226)):
                m=p+(r-p)*((i+.5)/ceil(l/6.226))
                if (m-self.fin).length>2.66:
                    self.pose("Sillage",m,cap(v),.733)
            for s in (-1,1):
                self.s.poutre(p+v*(.823*s)+Y*.007+u*.785,
                              r+v*(.823*s)+Y*.007-u*.785,.013,self.metal,LAITON,.033)

    def colimacon(self):
        d=self.d
        s=d["spirale"]
        m=s["debut"]
        r=s["rayon"]
        centre=self.fin
        h=d["cotes"][-1]
        e=s["largeur"]/2
        a,b=r-e,r+e
        chemin=[((q(p)-centre).normalized(),y) for p,y in zip(d["axe"][m:],d["cotes"][m:])]
        o,c=self.lot("Escalier"),self.c
        # Quatre marches à flanc ouvert dégagent l'accès transversal.
        # À la neuvième volée l'arrivée longe la première marche à rebours.
        # Son bord extérieur s'incline pour rejoindre la dalle sans ressaut.
        def retombee(i):
            return self.n==9 and i<8
        def bord(j,h):
            return h-.579*min(1.,(8-j)/4) if retombee(j) else h
        for i,((u,y),(v,t)) in enumerate(pairwise(chemin)):
            q0,q1=centre+Y*y,centre+Y*t
            milieu=(t+y)*.5-(.033 if i<2 else 0.)
            couleur=melange(self.pierre,self.r.uniform(.912,1.173))
            # Les faces d'appui se rejoignent sur chaque point du tracé.
            # Deux bandes font porter l'axe sur une arête, même en diagonale.
            ex0,ex1=bord(i,y),bord(i+1,t)
            # Au débouché radial, le flanc intérieur rejoint le sol sur
            # toute la première marche. La pente se résorbe en huit pas.
            def aile(j, hauteur):
                if self.n not in (1,4,6,7) or j>=9:
                    return 0.
                return min(hauteur, chemin[1][1]*(9-j)/8)
            e0,e1=aile(i,y),aile(i+1,t)
            for x,z,d0,d1 in ((a,r,y,t),(r,b,ex0,ex1)):
                A,B=q0+u*x-Y*(e0 if x==a else 0.),q1+v*x-Y*(e1 if x==a else 0.)
                C,D=centre+v*z+Y*d1,centre+u*z+Y*d0
                dalle(c,[A,B,C],NUIT)
                dalle(c,[A,C,D],NUIT)
            # Une marche mince laisse passer la première allée sous la volée.
            coins=[centre+u*a,centre+v*a,centre+v*b,centre+u*b]
            couche=[p+Y*milieu for p in coins]
            if retombee(i):
                couche[2]=coins[2]+Y*ex1
                couche[3]=coins[3]+Y*ex0
                # Le nez de marche conserve sa cote sur toute la bande intérieure.
                couche.insert(2,centre+v*r+Y*t)
                couche.append(centre+u*r+Y*y)
                panneaux=[couche[:3]+[couche[5]],couche[2:]]
            else:
                panneaux=[couche]
            for panneau in panneaux:
                dalle(o,panneau,couleur,GRÈS)
                dalle(o,[p-Y*.107 for p in panneau],NUIT,BLOC,-1)
            for j,(A,B) in enumerate(pairwise(couche+[couche[0]])):
                face=[A,B,B-Y*.107,A-Y*.107]
                if (u.cross(v)).y>0:
                    face.reverse()
                o.face(face,self.metal if j==0 else BLEU,CUIVRE)
            o.poutre(couche[-1]+Y*.009,couche[0]+Y*.009,.019,JAUNE,LAITON,.033)
            if retombee(i):
                o.poutre(centre+u*r+Y*(y+.009),couche[-2]+Y*.009,.018,JAUNE,LAITON,.031)
            if i>=4:
                for rayon in (a,b):
                    l=q0+u*rayon
                    f=q1+v*rayon
                    if rayon==b:
                        l+=Y*(ex0-y)
                        f+=Y*(ex1-t)
                    c.face([l,f,f+Y*1.038,l+Y*1.038],NUIT,FER)
                    o.poutre(l+Y*.167,f+Y*.167,.052,self.metal,FER)
                    if i%2==0:
                        o.fut(l,l+Y*1.042,.031,.023,self.metal,CUIVRE,7)
                        o.fut(l+Y*.846,l+Y*.985,.057,.033,JAUNE,LAITON,7)
                    if i%7==0 and rayon==a:
                        disque(o,l+Y*1.066,Y,.066,.148,self.lueur,LAMPE,8)
        for rayon in (a,b):
            o.courbe([centre+u*rayon+Y*((bord(i,y) if rayon==b else y)+1.032)
                      for i,(u,y) in enumerate(chemin[4:],4)],.045,
                     JAUNE if rayon==a else ETAIN,LAITON,8,lisser=True)
        for i,(u,y) in enumerate(chemin):
            if i%13==0:
                self.feu(centre+u*(r-.138)+Y*(y+1.645),self.lueur,4.529,1.441)
        # Gnomon suspendu. L'axe reste traversable au sol.
        o.fut(centre+Y*2.589,centre+Y*(h+2.862),.113,.249,ETAIN,FER,10)
        o.fut(centre+Y*2.346,centre+Y*2.591,.013,.224,self.lueur,LAMPE,10)
        for i,(u,y) in enumerate(chemin):
            if not i%9 and y>2.612:
                disque(o,centre+Y*y,Y,.352,.163,self.metal,LAITON,10)
                o.poutre(centre+Y*y,centre+u*a+Y*(y+.047),.111,self.metal,CUIVRE)
                disque(o,centre+Y*(y+.131),Y,.27,.078,self.lueur,LAMPE,10)
        self.sas(h,r,e)

    def sas(self,h,r,e):
        haut=q(self.d["haut"],h)
        u=(haut-q(self.d["axe"][-2],h)).normalized()
        # Palier tangent, avec un seuil perpendiculaire au sens de marche.
        v=(haut-self.fin-Y*h).normalized()
        u=v.cross(Y)*(1 if u.dot(v.cross(Y))>0 else -1)
        p=haut+u*.536
        for lot in self.c,self.s:
            lot.bloc(p-Y*.069,(1.072,.138,e*2.),BLEU,BLOC,equerre(u))
        for s in (-1,1):
            t=haut+v*(e*s)
            self.c.face([t,t+u,t+u+Y*1.036,t+Y*1.036],NUIT,FER)
            self.s.poutre(t+Y*1.031,t+u+Y*1.031,.083,JAUNE,LAITON)
        self.acces(haut+u*1.04,-u,7 if self.n==10 else self.n+1,haut=True)
        self.feu(haut+Y*1.822-u*.364,self.lueur,5.133,2.139)
        toit=h+3.127
        if self.h<toit:
            for a,b in pairwise(self.b["trappes"][0]):
                paroi(self.base,q(a),q(b),self.h,toit,
                      melange(self.pierre,self.r.uniform(.484,.753)))
                dalle(self.base,[q(a,toit),q(b,toit),self.fin+Y*toit],NUIT,BLOC,-1)
        for y in (self.h-.063,toit-.334):
            anneau(self.s,self.fin+Y*y,X,Z,r+e+.028,.056,ETAIN,FER,48)


def main():
    args=sys.argv[sys.argv.index("--")+1:]
    sortie=Path(args[0])
    plans=json.loads(Path(args[1]).read_text(encoding="utf-8"))
    SCENES["TourDunes"]="dunes"
    mat=preparer()
    lots={"dunes_parures":banque(mat,plans)}
    for b in plans:
        g=Salle(b)
        g.coque()
        g.courant()
        g.colimacon()
        decoration(g)
        lots[g.d["cle"]]=[o.finir(mat) for o in g.objets if o.faces]
        print(g.d["cle"],g.d["nom"],flush=True)
    livrer("TourDunes","dunes",lots,(3360.,-2720.,62.),105.,("Contacts","Ornements"))
    fichier=sortie/"jeu/monde/dunes.json"
    fichier.parent.mkdir(parents=True,exist_ok=True)
    source=registre([b["plan"] for b in plans])
    fichier.write_text(json.dumps(source,ensure_ascii=False,separators=(",",":"),allow_nan=False)+"\n",
                       encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
