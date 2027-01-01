"""Petites charpentes, étagères et escaliers sur un terrain déjà construit."""
from math import sin, cos, tau, pi  # noqa: F401
from random import Random
from fabrique_blender import (  # noqa: F401
    Fabrique, premier_montant, point as P, X,Y,Z, melange, radial, equerre, ROOT,
    cintre, feuille, FRUIT, TERRE, ÉMAIL, GRÈS, BOIS, FER, LAITON, TRONC, PLEIN,
    LAMPE, ÉTOFFE, TOILE, CUIVRE, CHAUX, VITRE, disque, anneau, pale, lanterne, cable,
)
from gradins_blender import gradins
from karluin_verger import brassee  # noqa: F401
from karluin_rue import gerbe,pot,banne  # noqa: F401
from stachion_abords import banc,bloc,support  # noqa: F401

MOKA, CEDRE, MIEL, BRIQUE, PLANCHE="512e29","934737","bd7740","a54b37","ad6137"
FERME, OR, LAIT, CRAIE, GREGE="393343","efb957","f9dfac","fff3d4","d2bda5"
BLEU, IRIS, LAGON, POMME, FEU="244c63","655373","258779","9fa532","ffc467"
CARMIN, SOLEIL, ROSE, MAUVE="b33745","f19739","d86966","9b689a"
VERTS=("366754","669345","91ac64")
FETES=(CARMIN,LAIT,LAGON,OR,IRIS)


class Lot:
    def __init__(self,g,nom,cle):
        self.g,self.cle=g,"damier_"+cle
        self.o=g.lot(self.cle,nom)
        self.d=g.lot(self.cle,"Proche"+nom)
        self.c=g.contact(self.cle,nom)
        self.r=Random(6206+sum((j+2)*ord(v) for j,v in enumerate(cle)))

    def finir(self):
        self.g.ajouter(self.cle,self.o,self.d,self.c)

    def bloc(self,p,dims,col,mat=BOIS,u=X):
        bloc(self.o,self.c,p,dims,col,mat,u)

    def sol(self,x0,x1,z0,z1,h,ton=PLANCHE,ep=.281):
        self.bloc(P(.5*(x0+x1),h-.5*ep,.5*(z0+z1)),(x1-x0,ep,z1-z0),ton)
        n=max(1,round((z1-z0)/.387))
        e=(z1-z0)/n
        for j in range(n):
            t=P((x0+x1)*.5,h+.006,z0+(j+.5)*e)
            pale(self.o,t,X,-Z,x1-x0-.016,e-.012,melange(ton,self.r.uniform(.858,1.128)),BOIS)
            for s in (-1,1):
                disque(self.d,t+Y*.006+X*s*((x1-x0)*.5-.131),Y,.017,.007,FERME,FER,6)

    def garde(self,a,b,h=1.038):
        v=b-a
        u=P(v.x,0.,v.z).normalized()
        n=max(1,round(v.length/.673))
        p,q=a+Y*h,b+Y*h
        self.c.face([a,b,q,p],MOKA)
        self.o.poutre(p,q,.108,MIEL)
        self.o.poutre(a+Y*.206,b+Y*.206,.118,MOKA)
        for i in range(n+1):
            t=a.lerp(b,i/n)
            if premier_montant(self.o,t,'damier',h):
                self.o.poutre(t-Y*.037,t+Y*(h+.034),.101,MOKA)
            if i==n:
                continue
            c=t+v*(.5/n)+Y*(h+.183)*.5
            m=u.cross(Y)
            self.d.poutre(c-v*(.43/n)-Y*.271,c+v*(.43/n)+Y*.271,.033,MIEL)
            self.d.poutre(c-v*(.43/n)+Y*.271,c+v*(.43/n)-Y*.271,.033,MIEL)
            disque(self.d,c,m,.098,.127,OR,LAITON,4)

    def vol(self,a,b,l,bas,main=True,*,fermer_debut=True):
        gradins(self.o,self.c,[a,b],l,teinte=PLANCHE,socle=MOKA,nez=MIEL,
                bas=bas,bord=.161,revers=True,fermer_debut=fermer_debut)
        if main:
            u=(b-a).cross(Y).normalized()
            for s in (-1,1):
                t=a+u*(l*.5-.087)*s
                q=b+u*(l*.5-.087)*s
                self.garde(t,q)
                self.o.poutre(t+Y*.069,q+Y*.069,.177,CEDRE)

    def feu(self,p,u=X,e=1.,ton=FEU,energie=1.74,rayon=6.9):
        lanterne(self.o,p,u,e,ton,FERME)
        self.g.eclairer(p-Y*.213,ton,rayon,energie,.019)


def fut(lot,p,h,e=.223,col=MOKA):
    support(lot.o,lot.d,lot.c,p,h,col,e)


def lamelle(o,a,b,rayon,teinte,mat,n=8):
    """Octogone à bouts biseautés. La dépouille est prise dans la longueur."""
    u=(b-a).normalized()
    e=min(.42*rayon,(b-a).length*.269)
    for x,y,r,s in ((a,a+u*e,.678,1.),(a+u*e,b-u*e,1.,1.),(b-u*e,b,1.,.678)):
        o.fut(x,y,rayon*r,rayon*s,teinte,mat,n)


def papier(lot,p,u,e,ton,allume=True):
    """Lampe de papier en fuseau, deux viroles et huit côtes de bambou."""
    o,d=lot.o,lot.d
    v=u.cross(Y)
    # Chaque côte est une bande extérieure. Pas de capuchons entre anneaux jointifs.
    n=8
    for y,r,h,s in ((-.337,.136,.143,.26),(-.194,.26,.185,.301),
                    (-.009,.301,.214,.248),(.205,.248,.142,.135)):
        o.fut(p+Y*y*e,p+Y*(y+h)*e,r*e,s*e,ton,LAMPE if allume else ÉTOFFE,n,cap=False)
        for j in range(n):
            w=(u*cos(j*tau/n)+v*sin(j*tau/n))*e
            a=p+Y*y*e+w*(r+.003)
            b=p+Y*(y+h)*e+w*(s+.003)
            t=Y.cross(w)*.009
            d.face([a-t,a+t,b+t,b-t],MIEL,BOIS)
    for s in (-1,1):
        disque(o,p+Y*(s*.346*e),Y,.161*e,.061*e,MOKA,BOIS,10)
        disque(d,p+Y*(s*.368*e),Y,.135*e,.042*e,OR,LAITON,10)
    d.fut(p-Y*.371*e,p-Y*.616*e,.018*e,.054*e,CARMIN,ÉTOFFE,7)


def guirlande(lot,a,b,n,creux,teintes=FETES,e=.91):
    cable(lot.o,a,b,creux,.022,n=2*n+1)
    for i in range(n):
        k=(i+.5)/n
        p=a.lerp(b,k)-Y*(4*k*(1.-k)*creux)
        t=lot.r.uniform(.097,.316)
        lot.d.poutre(p+Y*.023,p-Y*(t+.112),.019,MOKA)
        papier(lot,p-Y*(t+.357*e),X,e,teintes[i%len(teintes)],i%3!=1)


def ecrin(lot,p,u,l,h,col,table=True):
    """Rayonnage de l'atelier des lanternes, ouverture selon u × Y."""
    o,d,r=lot.o,lot.d,lot.r
    v=u.cross(Y)
    lot.bloc(p+Y*h*.5-v*.219,(l,h,.178),MOKA,BOIS,u)
    for s in (-1,1):
        lot.bloc(p+Y*h*.5+u*s*(l*.5-.061),(.12,h,.731),col,BOIS,u)
    for j in range(3):
        q=p+Y*(.639+j*.937)
        lot.bloc(q,(l,.127,.724),CEDRE,BOIS,u)
        o.bloc(q+v*.366,(l,.049,.043),OR,LAITON,equerre(u))
        for k in range(5):
            t=q+u*(k-2)*l*.18+v*.112
            if (j+k)%4:
                f=r.uniform(.634,.961)
                couleur=FETES[(j+k)%5]
                if col==IRIS or (col==CARMIN and j==1):
                    # Rouleaux de fibres. L'étagère étroite de couleur iris est un présentoir.
                    for i in (-1,0,1):
                        a=t+Y*.059+u*i*.134
                        o.fut(a,a+Y*f*.541,.069,.069,FETES[(i+j+k)%5],ÉTOFFE,7)
                        disque(d,a+Y*f*.268,Y,.073,.049,OR,LAITON,7)
                else:
                    papier(lot,t+Y*(.058+f*.364),u,f,couleur,False)
            else:
                for i in range(j+2):
                    disque(d,t+Y*(.117+i*.093),Y,.189,.089,FETES[(i+j+k)%5],ÉTOFFE,10)
    if table:
        p+=v*1.443
        lot.bloc(p+Y*.404,(l,.812,.867),CEDRE,BOIS,u)
        o.bloc(p+Y*.858,(l+.206,.102,1.04),MIEL,BOIS,equerre(u))
        for i in range(5):
            t=p+u*l*.16*(i-2)+Y*.908
            if i%2:
                for j in range(6):
                    a=t+Y*(.084+j*.047)+v*(.051*j-.207)
                    lamelle(d,a-u*.299,a+u*.299,.057,FETES[j%5],ÉTOFFE)
            else:
                disque(o,t+Y*.134,Y,.178,.276,FETES[i],ÉMAIL,9)
                for j in range(6):
                    w=radial(j*2.399)
                    a=t+w*.163+Y*r.uniform(.491,.684)
                    d.poutre(t+Y*.193,a,.027,MIEL)
                    d.fut(a,a+Y*.082,.026,.008,MOKA,BOIS,6)


def coffrage(lot,p,u,l,h,col=CEDRE):
    """Les joints décalés des petites pièces de bois restent visibles de près."""
    n=round(h/.241)
    v=u.cross(Y)
    lot.bloc(p+Y*h*.5,(l,h,.296),col,BOIS,u)
    for j in range(n):
        a=-l*.5
        while a<l*.5-.019:
            b=min(l*.5,a+lot.r.uniform(.89,2.184))
            if l*.5-b<.28:
                b=l*.5
            q=p+Y*((j+.5)*h/n)+u*((a+b)/2)+v*.189
            lot.o.bloc(q,(b-a-.013,h/n-.016,.111),
                       melange(col,lot.r.uniform(.766,1.27)),BOIS,equerre(u))
            a=b

def rive(lot,p,u,l,prof,h,ton):
    """Petit toit à pentes brisées et débords relevés sur les fermes latérales."""
    o,d=lot.o,lot.d
    v=u.cross(Y)
    def ligne(c):
        return [p+u*c+v*prof*t+Y*(y*h+.26*abs(2*c/l)**5)
                for t,y in ((-.5,0.),(-.351,.18),(0.,1.),(.351,.18),(.5,0.))]
    a,b=p+u*l*.5,p-u*l*.5
    for s in (-1,1):
        q=p+u*(l*.5-.532)*s-Y*.212
        o.poutre(q-v*prof*.43,q+v*prof*.43,.24,CEDRE)
        o.poutre(a+v*s*.44*prof,b+v*s*.44*prof,.183,MOKA)
        for t in (a,b):
            o.poutre(t+v*s*.44*prof,t+v*s*.44*prof+Y*.306,.132,MIEL)
    n=max(6,round(l/.449))
    for j in range(n+1):
        a=ligne((j/n-.5)*l)
        if j:
            for i in range(len(a)-1):
                f=[b[i],b[i+1],a[i+1],a[i]]
                o.face(f,melange(ton,lot.r.uniform(.846,1.193)),ÉMAIL)
                o.face([q-Y*.116 for q in reversed(f)],CEDRE,BOIS)
        for aa,bb in zip(a,a[1:]):
            if j in (0,n):
                o.poutre(aa-Y*.077,bb-Y*.077,.191,MIEL)
                d.poutre(aa+Y*.033,bb+Y*.033,.057,OR,LAITON)
            else:
                d.poutre(aa,bb,.058,melange(ton,1.294))
                d.poutre(aa-Y*.127,bb-Y*.127,.069,MOKA)
        if j:
            for i in (0,2,4):
                o.poutre(a[i]-Y*.034,b[i]-Y*.034,.169,ton if i==2 else CEDRE)
        b=a
    for s in (-1,1):
        q=ligne(s*l*.5)[2]
        o.fut(q,q+Y*.663,.139,.028,OR,LAITON,6)
        o.boule(q+Y*.338,(.149,.171,.149),OR,LAITON,8,4)


def vasque(lot,p,col,e=1.,ton=VERTS):
    lot.c.bloc(p+Y*.417*e,(.768*e,.839*e,.768*e),col)
    pot(lot.o,p,.433*e,.867*e,col,True)
    gerbe(lot.o,p+Y*.844*e,lot.r,1.542*e,True,ton,21)


def pavement(lot,p,n,l,r,teintes,etoile=0.):
    """Lit d'éclats sur un sol plat. Trois joints continus arrêtent les rayons."""
    def point(a,x,relief=0.):
        return p+radial(a)*x+Y*(.022+relief)
    def panneau(*points,col):
        a,b,c=points[:3]
        lot.o.face(points if (b-a).cross(c-a).y>0 else list(reversed(points)),col,GRÈS)
    for k in range(n):
        v=k*tau/n
        ton=lot.r.choice(teintes)
        demi=pi/n
        if etoile:
            a=point(v-demi*.857,l)
            b=point(v,.5*(l+r))
            c=point(v+demi*.857,l)
            for s in (-1,1):
                m=point(v+s*demi*.453,(l+r)*.5)
                t=point(v,r-(.163 if k%2 else .567)*etoile)
                panneau(a if s==-1 else c,m,b,col=ton)
                panneau(b,m,t,col=melange(ton,1.18 if s<0 else .914))
        else:
            d=demi*.979
            panneau(point(v-d,l),point(v-d,r),point(v+d,r),point(v+d,l),col=ton)
    for d in (l,r):
        anneau(lot.d,p+Y*.014,X,Z,d,.019,teintes[0],GRÈS,n*2)
