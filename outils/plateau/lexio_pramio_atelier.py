"""Le motif de Lexio conserve sa pose et ses contacts dans une banque propre."""
# ruff: noqa: F403,F405,F401
from lexio_volupta_ouvrage import *
from lexio_casino_ouvrage import assise,pilier,BRONZE
from lexio_ville_atelier import croisee,toit,etoile
from lexio_pramio_plan import *
from stachion_galey_ouvrage import Lot as Ouvrage
from karluin_rue import caisse,baril,vantail,jardiniere

CHAUME,ARGILE,OLIVE,ROUILLE="d8953d","ba5738","606b34","8a3527"
AMBRE,OCRE,PAILLE,DATTE="ffc45e","d69a58","f9d687","653625"
SAUGE,IRIS,TERRECUITE,LAIT="568077","505a8a","9c4937","ffedca"
VIGNE,FORET,CUIR,AZUR="73933b","315245","8c4a31","23798b"
C=P(CENTRE[0],SOL,CENTRE[1])
TOITS=(ARGILE,ROUILLE,CHAUME,OLIVE,TERRECUITE,IRIS,PETROLE)
PEINTURES=(AZUR,ROUILLE,OLIVE,INDIGO,LAGON,CHENE,PRUNE,SAUGE)


class Motif(Lot):
    def __init__(self,g,cle,nom):
        self.g,self.cle,self.nom=g,cle,"Pramio"+nom
        self.modele=True
        self.o=g.lot(cle,self.nom,modele=True)
        self.d=g.lot(ORN,"Proche"+self.nom,modele=True)
        self.c=g.contact(cle,self.nom)
        self.r=Random(4172+sum((j+7)*ord(v) for j,v in enumerate(nom)))

    def finir(self):
        self.g.ajouter(self.cle,self.o,self.c)
        self.g.ajouter(ORN,self.d)
        return self

    def pose(self,p,a=0.,e=1.,fin=72,loin=0):
        self.g.pose(self.cle,self.nom,p,a,e,loin)
        if self.d.faces:
            self.g.pose(ORN,self.d.nom,p,a,e,fin)


class Fixe(Ouvrage):
    def __init__(self,g,cle,nom):
        self.g,self.cle=g,"pramio_"+cle
        self.o=g.lot(self.cle,"Pramio"+nom)
        self.d=g.lot(self.cle,"ProchePramio"+nom)
        self.c=g.contact(self.cle,"Pramio"+nom)
        self.r=Random(1147+sum((j+3)*ord(v) for j,v in enumerate(cle)))


def corolle(o,q,u,v,r,ton):
    """Un épi à neuf grains autour d'un soleil en laiton."""
    w=u.cross(v)
    disque(o,q,w,r,.041,ton,ÉMAIL,16)
    etoile(o,q+w*.025,u,v,.966*r,PAILLE,9,.454)
    disque(o,q+w*.037,w,.372*r,.031,AMBRE,LAITON,10)


def fut(o,p,h,r,col=SEL):
    for a,b,u,v,t in ((0.,.223,1.431,1.369,TUF),(.206,.459,1.31,1.,CREME),(.451,h-.49,1.,.877,col),
                      (h-.48,h-.233,.943,1.281,OCRE),(h-.226,h,1.39,1.456,LAIT)):
        o.fut(p+Y*a,p+Y*b,u*r,v*r,t,GRÈS,8)
    disque(o,p+Y*.48,Y,r*1.092,.076,AZUR,ÉMAIL,8)


def palissade(o,d,p,u,l,ton):
    v=u.cross(Y)
    for h in (.151,.98):
        o.bloc(p+Y*h,(l,.112,.119),ton,BOIS,equerre(u))
    n=max(2,round(l/.441))
    for j in range(n+1):
        t=p+u*l*(j/n-.5)
        o.bloc(t+Y*.548,(.081,.872,.082),ton,BOIS,equerre(u))
        if j<n:
            q=t+u*l/(2*n)+Y*.552
            chevron(d,q+v*.027,u,Y,l*.44/n,.336,OCRE)


def arche(o,d,p,u,l,h,ton=CREME):
    """Un arc entre deux axes de colonnes et deux écoinçons ajourés."""
    v=u.cross(Y)
    r=l*.5-.216
    haut=min(l*.31,1.399)
    t=p+Y*(h-haut-.227)
    cintre(o,t,u,v,r,haut,.223,.519,ton,GRÈS,12)
    cintre(d,t+v*.282,u,v,r+.128,haut+.129,.065,.065,OCRE,GRÈS,12)
    for s in (-1,1):
        disque(o,t+u*(l*.366*s)+Y*(haut*.9),v,.228,.319,AZUR,ÉMAIL,8)
        disque(d,t+u*(l*.366*s)+Y*(haut*.9)+v*.163,v,.127,.067,OR,LAITON,7)
