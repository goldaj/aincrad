"""Une salle cintrée, avec une seule table et six sièges. Niveaux intérieurs."""
# ruff: noqa: F403,F405
from friben_ville_atelier import *
from karluin_rue import baril

VEINE,MIEL_CLAIR,NOISETTE="743616","d6934d","aa6230"
H=niveau(12)


def bois_coupe(o,d,p,r,demi=False):
    """Tranche de tronc, écorce irrégulière et cernes concentriques excentrés."""
    n=21 if demi else 22
    def bord(i,t):
        a=(i/n-.5)*(pi if demi else tau)
        return p+radial(a)*r*(.986+.022*sin(7.*a)+.014*sin(3.*a))*t+X*r*.037*(1.-t)
    for i in range(n):
        a,b=bord(i,1.),bord(i+1,1.)
        c,e=bord(i,.945),bord(i+1,.945)
        o.face([p+X*r*.041,e,c],MIEL_CLAIR,BOIS)
        o.face([c,e,b,a],CHENE,TRONC)
        o.face([a,b,b-Y*.124,a-Y*.124],VEINE,TRONC)
        o.face([p-Y*.124,a-Y*.124,b-Y*.124],NOISETTE,BOIS)
        for t in ((.111,.182,.264,.436,.543,.583,.626,.814,.883) if demi else (.183,.314,.431,.597,.808)):
            d.face([bord(i,t)+Y*.004,bord(i+1,t)+Y*.004,bord(i+1,t+.018)+Y*.004,
                    bord(i,t+.018)+Y*.004],NOISETTE,BOIS)
    if demi:
        a,b=bord(0,1.),bord(n,1.)
        o.face([b,a,a-Y*.124,b-Y*.124],CHENE,BOIS)


def tabouret(m,p):
    m.c.fut(p,p+Y*.49,.261,.271,MIEL,PLEIN,9)
    m.o.fut(p,p+Y*.393,.226,.183,VEINE,TRONC,10)
    disque(m.o,p+Y*.089,Y,.242,.062,MERISIER,BOIS,10)
    bois_coupe(m.o,m.d,p+Y*.489,.289)


def broc(o,p,u,r):
    disque(o,p+Y*.097,Y,r,.175,NOISETTE,BOIS,10)
    disque(o,p+Y*.186,Y,r*.863,.017,SOMBRE,BOIS,10)
    for y in (.031,.137):
        disque(o,p+Y*y,Y,r*1.034,.019,BRONZE,LAITON,10)
    anneau(o,p+Y*.1+u*r,u,Y,r*.783,.014,MIEL,BOIS,9)


def gland(o,p,u):
    v=u.cross(Y)
    o.boule(p,(.091,.139,.111),BRONZE,LAITON,12,7)
    o.fut(p+Y*.051,p+Y*.103,.142,.118,"996231",LAITON,12)
    disque(o,p+Y*.051,Y,.148,.037,OR,LAITON,12)
    o.poutre(p+Y*.111,p+Y*.186+u*.039,.043,OR,LAITON)
    for i in range(5):
        d=(u*(i-2)*.037)
        disque(o,p+v*.106+Y*.089+d,v,.013,.024,OR,LAITON,6)


def porte(m):
    """Porte brune rabattue côté galerie. Le retour reste ouvert à pied."""
    o=m.o
    q=V(-2.836,H,8.218)
    m.paroi(q,Z,4.728,4.077,.181,((0.,1.659,0.,2.532),),SILEX)
    for s in (-1,1):
        a=q+Z*.911*s
        o.bloc(a+Y*1.308,(.333,2.638,.166),MERISIER,BOIS)
        for h in (.188,2.354):
            o.bloc(a+Y*h,(.389,.217,.207),BRONZE,LAITON)
    o.bloc(q+Y*2.569,(.354,.219,2.119),MERISIER,BOIS)
    a=q+X*.86+Z*.866
    m.bloc(a+Y*.578,(1.574,1.128,.134),VEINE,BOIS)
    m.bloc(a+Y*2.178,(1.577,.546,.134),MERISIER,BOIS)
    for s in (-1,1):
        m.bloc(a+X*.691*s+Y*1.539,(.186,.836,.126),VEINE,BOIS)
        t=a+Y*1.53+Z*.031*s
        pale(o,t,X*s,Y,1.196,.774,"e4cfaa",VITRE)
        cadre(o,t+Z*.052*s,X,1.229,.834,MIEL,BOIS,.087,.098)
        for i in range(-2,3):
            o.bloc(t+X*.189*i+Z*.053*s,(.021,.739,.027),MIEL,BOIS)
        gland(o,a+Z*.132*s+Y*2.168,X*s)
        disque(o,a+X*.534+Z*.153*s+Y*.949,Z,.066,.148,OR,LAITON,9)
        for i in range(6):
            o.bloc(a+Y*.586+X*(i-2.5)*.242+Z*s*.073,(.226,1.054,.031),
                   melange(CHENE,.861+.174*sin(i)),BOIS)
    gland(o,q+X*.217+Z*1.126+Y*1.714,-Z)
    m.feu(q+X*.137+Y*2.087-Z*1.194,-Z,.814,1.418,"ffb156")
    m.g.eclairer(q+X*1.119+Y*1.969-Z*.411,"ffd496",4.563,.841,.013)
    # Battants de l'office, visibles au-delà du comptoir.
    t=V(-5.189,H,6.042)
    for s in (-1,1):
        o.bloc(t+X*.321*s+Y*1.387,(.583,1.219,.127),MIEL,BOIS)
        cadre(o,t+X*.321*s+Y*1.387+Z*.083,X,.428,1.024,MERISIER,BOIS,.043,.041)
        for y in (1.041,1.798):
            disque(o,t+X*.538*s+Y*y+Z*.089,Z,.044,.036,OR,LAITON,7)


def voute(m):
    o=m.o
    for z in (5.884,10.537):
        m.bloc(V(-6.081,H+2.123,z),(6.521,4.278,.206),SCHISTE,ROC)
        o.bloc(V(-6.082,H+.552,z+(.121 if z<7 else -.121)),(6.383,1.114,.059),MERISIER,BOIS)
    m.bloc(V(-9.306,H+2.111,8.213),(.189,4.257,4.844),PIERRE,ROC)
    # Fermer le sas autour du dernier retour.
    m.bloc(V(-.884,H+1.943,9.264),(3.957,3.966,.158),PIERRE,ROC)
    m.bloc(V(-.637,H+1.943,6.427),(4.533,3.966,.153),PIERRE,ROC)
    for i in range(20):
        x=-9.138+i*.312
        o.bloc(V(x,H+.008,8.211),(.303,.024,4.513),melange(NOISETTE,.79+.114*sin(i*2.31)),BOIS)
    for i in range(7):
        a=V(-9.141+i*1.023,H+2.158,8.212)
        cintre(o,a,Z,X,2.199,1.316,.182,.122,MERISIER,BOIS,16)
        for s in (-1,1):
            o.bloc(a+Z*2.135*s-Y*1.067,(.123,2.17,.125),VEINE,BOIS)
    a=V(-6.075,H+2.158,8.212)
    cintre(o,a,Z,X,2.271,1.437,.178,6.379,SCHISTE,ROC,24,claveaux=True)
    m.feu(V(-9.184,H+1.925,8.211),-Z,.962,.856,"f89b42")
    m.feu(V(-4.171,H+1.918,10.397),-X,1.072,.824,"f2a04b")
    m.feu(V(-5.921,H+2.009,6.028),X,.816,.761,"ffb65e")


def taverne(g):
    m=Lot(g,"gland","Taverne")
    o,d=m.o,m.d
    voute(m)
    porte(m)
    q=V(-9.121,H,8.217)
    m.c.fut(q+X*.46,q+X*.46+Y*.821,.571,.579,MIEL,PLEIN,12)
    o.fut(q+X*.467,q+X*.467+Y*.736,.315,.199,CHENE,TRONC,11)
    bois_coupe(o,d,q+Y*.817,1.189,True)
    for t in (-.943,0.,.943):
        u=radial(t)
        tabouret(m,q+u*1.706)
        broc(d,q+u*.867+Y*.827,u.cross(Y),.078)
    disque(o,q+X*.476+Y*.838,Y,.266,.048,TUF,BOIS,12)
    for i in range(3):
        d.boule(q+X*.473+Z*.134*(i-1)+Y*.907,(.102,.067,.067),MIEL,BOIS,9,5)
    t=V(-4.317,H,6.796)
    m.bloc(t+Y*.462,(2.432,.897,.619),CHENE,BOIS)
    m.bloc(t+Y*.947,(2.571,.109,.706),NOISETTE,BOIS)
    for i in (-1,0,1):
        tabouret(m,t+X*i*.807+Z*.689)
        broc(d,t+X*i*.807+Y*1.009,X,.083)
    for i in range(11):
        o.bloc(t+X*.213*(i-5)+Z*.329+Y*.473,(.181,.836,.062),melange(MERISIER,1.+.133*sin(i)),BOIS)
    for y in (1.189,1.811,2.422):
        a=V(-3.831,H+y,6.139)
        o.bloc(a,(1.314,.071,.328),MIEL,BOIS)
        for j in range(4):
            broc(d,a+X*(j-1.5)*.289+Y*.045,X,.072)
    for x in (-7.15,-7.87):
        p=V(x,H,10.033)
        baril(o,p,.812,.316,10)
        m.c.fut(p,p+Y*.826,.33,.32,CHENE,PLEIN,8)
    m.ajouter()
