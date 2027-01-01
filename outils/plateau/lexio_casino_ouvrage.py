"""Enduit blanc et émaux. Repère de jeu absolu, en mètres."""
# ruff: noqa: F403,F405,F401
from lexio_volupta_ouvrage import *
from lexio_volupta_maisons import baie,dalles
from lexio_casino_plan import *
from stachion_galey_ouvrage import Lot as Ouvrage
from stachion_galey_ouvrage import losange

NUIT,OMBRE,GRIS="18354a","22212b","646971"
GRENAT,MENTHE,AMB,AMARANTE="8a2143","478675","ffcf77","723149"
BLEU,IVOIRE,VELOURS="33527d","f6ebcb","205462"
ARDOISE,BRONZE,GRANIT="464151","c58b4d","493b48"


class Lot(Ouvrage):
    def __init__(self,g,cle,nom):
        self.g,self.cle=g,"casino_"+cle
        self.o=g.lot(self.cle,"Casino"+nom)
        self.d=g.lot(self.cle,"ProcheCasino"+nom)
        self.c=g.contact(self.cle,"Casino"+nom)
        self.r=Random(7782+sum((j+3)*ord(v) for j,v in enumerate(cle)))

    def salle(self,x0,x1,z0,z1,h,ep=.319,ton=CREME,ouvertures=()):
        """Coupes des trémies dans les coordonnées de la rue."""
        xs=sorted({x0,x1}|{x for a,b,_,_ in ouvertures for x in (a,b)})
        for a,b in zip(xs,xs[1:]):
            bas=z0
            for c,d in sorted((c,d) for m,n,c,d in ouvertures if a<n and b>m)+[(z1,z1)]:
                if c>bas:
                    self.bloc(P((a+b)*.5,h-ep*.5,(c+bas)*.5),(b-a,ep,c-bas),ton)
                bas=d

    def mur(self,x0,z0,x1,z1,y,h,baies=(),col=SEL,ep=.326):
        a,b=P(x0,y,z0),P(x1,y,z1)
        u=(b-a).normalized()
        self.paroi((a+b)*.5,u,(b-a).length,h,ep,baies,col)

    def porte(self,p,u,l,h,col=GRENAT,ouvert=True):
        """Battants rabattus, emblème aux deux faces et cadre de marbre."""
        v=u.cross(Y)
        o,d=self.o,self.d
        for s in (-1,1):
            t=p+u*s*(l*.5+.144)
            o.bloc(t+Y*h*.5,(.296,h,.536),TUF,GRÈS,equerre(u))
            for y in (.241,h-.271):
                o.bloc(t+Y*y,(.431,.298,.61),IVOIRE,GRÈS,equerre(u))
                o.bloc(t+Y*(y+.17),(.442,.044,.629),OR,LAITON,equerre(u))
            w=v if ouvert else u
            q=p+u*s*(l*.5+.064)+v*(.34+l*.245) if ouvert else p+u*s*l*.25
            q+=Y*h*.5
            self.bloc(q,(l*.492,h-.031,.133),col,BOIS,w)
            for sign in (-1,1):
                a=w*sign
                b=a.cross(Y)
                t=q+b*.091
                cadre(d,t,a,l*.424,h-.194,BRONZE,LAITON,.061,.041)
                losange(d,t+b*.032,a,l*.184,h*.367,OR,.035)
                rosace(d,t+b*.053,a,Y,min(l*.129,.403),LAGON)
                disque(d,t+b*.067+a*l*.177,b,.089,.147,OR,LAITON,8)
        o.bloc(p+Y*(h+.136),(l+.631,.319,.519),CREME,GRÈS,equerre(u))

    def rampe(self,a,b):
        u=(b-a).normalized()
        self.c.face([a,b,b+Y*1.038,a+Y*1.038],OR)
        treillis(self.o,self.d,(a+b)*.5+Y*.029,u,(b-a).length,1.,BRONZE,max(2,round((b-a).length/.654)))

    def applique(self,p,u=X,e=1.):
        v=u.cross(Y)
        o=self.o
        q=p+v*.444
        o.bloc(p,(.253,.965,.134),NUIT,ÉMAIL,equerre(u))
        o.poutre(p-Y*.416,q-Y*.196,.076,OR,LAITON)
        for t in (q-Y*.28*e,q+Y*.281*e):
            disque(o,t,Y,.243*e,.096*e,BRONZE,LAITON,8)
        disque(o,q,Y,.206*e,.486*e,AMB,LAMPE,8)
        self.g.eclairer(q+v*.193,FEUX[1],5.16,1.482*e,.017)


def tapis(o,p,u,l,prof,col):
    v=u.cross(Y)
    pale(o,p,u,-v,l,prof,col,ÉTOFFE)
    for s in (-1,1):
        for i,teinte in enumerate((OR,NACRE)):
            t=p+Y*.01
            pale(o,t+u*s*(l*.5-.186-i*.126),u,-v,.071,prof-.228,teinte,ÉTOFFE)
            pale(o,t+v*s*(prof*.5-.186-i*.126),u,-v,l-.228,.071,teinte,ÉTOFFE)
        for j in range(9):
            q=p+Y*.017+v*s*(prof*.5-.457)+u*l*(j-4)*.098
            chevron(o,q,u,-v,.139,.086,OR,ÉTOFFE)


def applique_diamant(o,p,u,r,col):
    v=u.cross(Y)
    chevron(o,p,u,Y,r*.817,r*1.424,col)
    chevron(o,p+v*.029,u,Y,r*.727,r*1.269,OR)
    chevron(o,p+v*.062,u,Y,r*.643,r*1.171,col)
    rosace(o,p+v*.096,u,Y,r*.48,SEL)


def assise(lot,p,u,ton,prof=1.06,large=1.47):
    v=u.cross(Y)
    o,d=lot.o,lot.d
    lot.bloc(p+Y*.244,(large,.467,prof),CHENE,BOIS,u)
    lot.bloc(p+Y*.733-v*prof*.414,(large,.652,.187),ton,ÉTOFFE,u)
    o.bloc(p+Y*.489,(large+.051,.164,prof+.048),ton,ÉTOFFE,equerre(u))
    for i in (-1,1):
        a=p+Y*.648+u*i*(large*.5-.041)
        o.bloc(a,(.126,.157,prof+.025),MIEL,BOIS,equerre(u))
        o.bloc(a-Y*.098+v*prof*.428,(.104,.26,.096),CHENE,BOIS,equerre(u))
        disque(d,a+v*prof*.491,v,.076,.059,OR,LAITON,7)


def seuil(lot,p,u,large):
    """Le dernier demi-mètre monte à la dalle. p sur l'arête du dallage."""
    v=u.cross(Y)
    q=p+v*.579-Y*.084
    w=u*(large*.5)
    lot.face([p-w,q-w,q+w,p+w],TUF,GRÈS)


def palme(lot,p,e,col=BLEU):
    """Jarre tournée avec arceaux de feuillage jusqu'au sol."""
    pot(lot.o,p,.484*e,.792*e,col,True,12)
    lot.c.bloc(p+Y*.392*e,(.847*e,.784*e,.847*e),col)
    for i in range(16):
        u=radial(2.4*i)
        v=u.cross(Y)
        t=p+Y*.751*e
        a=lot.r.uniform(.78,1.36)
        h=lot.r.uniform(.497,.845)+.064*i
        chemin=[t+(Y*(h*w*(1.9-w)-.479*w*w)+u*a*w*(1.-.023*i))*e for w in (0.,.26,.545,.77,1.)]
        ton=lot.r.choice(("16605a","327354","318666","80af58","75aa77"))
        for j,(b,c) in enumerate(zip(chemin,chemin[1:])):
            for s in (-1,1):
                k=(Y*.492+v*s)*e
                l1,l2=(.012,.067,.135,.087,.007)[j:j+2]
                lot.o.face([b,c,c+k*l2,b+k*l1],melange(ton,1.+.093*s),LIMBE)
            flanc=v*.008*e
            lev=Y*.007*e
            lot.d.face([b+lev-flanc,c+lev-flanc,c+lev+flanc,b+lev+flanc],"adae56",TRONC)


def pilier(lot,p,h,r,col=SEL):
    lot.fut(p,p+Y*h,r,r*.914,col,GRÈS,12)
    for q,s in ((p,1.),(p+Y*h,-1.)):
        for y,ray,hauteur,ton in ((.09,1.39,.186,TUF),(.271,1.224,.186,col),(.393,1.103,.079,BRONZE)):
            disque(lot.o,q+Y*y*s,Y,ray*r,hauteur,ton,GRÈS if ton!=BRONZE else LAITON,12)
    for j in range(8):
        u=radial(j*tau/8)
        lot.d.poutre(p+Y*.388+u*r,p+Y*(h-.393)+u*r*.914,.038,IVOIRE,GRÈS)


def coquille(o,p,u,r,col=CIEL):
    """Tympan traversé de nervures en éventail."""
    v=u.cross(Y)
    q=p+Y*r*.038
    for i in range(12):
        def bord(t):
            return q+u*(r*cos(t*pi/12))+Y*(r*.809*sin(t*pi/12))
        a,b=bord(i),bord(i+1)
        o.face([q,a,b],melange(col,1.+.144*(i%2)),ÉMAIL)
        o.poutre(a,b,.085*r,BRONZE,LAITON)
        o.poutre(q+v*.025,a,.024*r,OR,LAITON)
    disque(o,q+v*.039,v,r*.193,.083,OR,LAITON,12)
