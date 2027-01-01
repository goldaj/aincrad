"""Pierres chaudes et céramique de Tripla, sur le versant de l'étang."""
from math import cos,sin,pi,tau
from fabrique_blender import (
    BLOC, BOIS, CUIVRE, FER, FRUIT, GRÈS, LAITON, LAMPE, PLEIN, ROC, TERRE, VITRE,
    X,Y,Z,ÉMAIL,ÉTOFFE, anneau, cable, cintre, corolle, disque, feuille,
    lanterne, melange, pale, point, radial, rosace)
from stachion_rues import socle
from stachion_auberge import relief
from lexio_ville_atelier import croisee,etoile

PAILLE,IVOIRE,ARGILE,FUMÉE="d6af84","fce4b5","ba805e","866951"
GRÈGE,OMBRE,NOIX,MIEL="bbb6a4","576171","5e3325","b87342"
SANG,LAQUE,FERME,FONCÉ="ab3e36","8d4836","aa6944","273344"
JADE,LAGON,AZUR,VERT="28776d","379dad","315786","689771"
OR,LAIT,GLACE,CRAIE="e4aa54","ffe5a7","9bd0c2","e0d1b4"
VIOLET,COBALT,BRONZE="643b72","2c456e","9f6234"
PANNEAUX=(LAGON,AZUR,VIOLET,SANG,OR,JADE,GLACE)


def rosier(o,d,q,u,r,n=12):
    """Rosace sur trois couronnes. Les nervures suivent les mêmes pointes que le verre."""
    v=u.cross(Y)
    def p(i,f,h=.0):
        a=tau*i/n
        return q+(u*cos(a)+Y*sin(a))*r*f+v*h*r
    disque(o,q,v,r,.064*r,FONCÉ,FER,3*n)
    for k in range(n):
        def a(x,f):return p(k+x,f,.039)
        b,m,t,l=a(0.,.162),a(-.48,.53),a(0.,.821),a(.48,.53)
        verre=PANNEAUX[(k+n)%7]
        o.face([b,m,t,l],verre,VITRE)
        for x in (-1,1):
            o.face([a(.478*x,.536),a(.497*x,.834),a(.036*x,.821)],GLACE if x<0 else AZUR,ÉMAIL)
        for origine,fin in ((b,m),(m,t),(t,l),(l,b)):
            d.fut(origine,fin,.011*r,.011*r,OR,LAITON,5,cap=False)
        o.face([a(-.109,.472)+v*.008,a(.0,.379)+v*.008,a(.109,.472)+v*.008,a(.0,.613)+v*.008],
               LAIT if k%3 else GLACE,LAMPE)
        # Relever les losanges sous la monture.
        d.courbe([p(k+j*.077,.856+.056*sin(j*pi/13),.056) for j in range(14)],.009*r,OR,LAITON,5)
        disque(d,p(k+.5,.902,.045),v,.028*r,.041*r,IVOIRE,ÉMAIL,7)
    for rad,section,ton in ((1.046,.058,ARGILE),(.96,.041,IVOIRE),(.855,.019,OR),(.166,.023,OR)):
        anneau(o,q+v*r*.054,u,Y,r*rad,r*section,ton,GRÈS if rad>.93 else LAITON,n*4)
    disque(o,q+v*r*.049,v,r*.152,r*.051,JADE,ÉMAIL,n*2)
    etoile(d,q+v*r*.078,u,Y,r*.144,LAIT,n,.586,LAMPE)


def colonne(o,d,c,q,h,e=1.,ton=PAILLE):
    if c is not None:c.fut(q-Y*.084,q+Y*h,.319*e,.252*e,PAILLE,PLEIN,8)
    o.fut(q+Y*.23*e,q+Y*(h-.2*e),.281*e,.225*e,ton,GRÈS,12,nuance=.056)
    for y,r,t,col in ((.1,.443,.241,ARGILE),(.272,.381,.139,IVOIRE),
                      (.395,.327,.134,JADE),(.488,.321,.054,OR),
                      (-.037,.419,.146,ARGILE),(-.172,.358,.171,IVOIRE),
                      (-.293,.302,.109,JADE),(-.378,.298,.061,OR)):
        disque(o,q+Y*(y*e+(h if y<0 else 0.)),Y,r*e,t*e,col,GRÈS if col in (ARGILE,IVOIRE) else ÉMAIL,10)
    for i in range(8):
        v=radial(i*pi/4)
        d.poutre(q+Y*.501*e+v*.274*e,q+Y*(h-.376*e)+v*.223*e,.019*e,IVOIRE,GRÈS)
        d.fut(q+v*.229*e+Y*(h-.599*e),q+v*.313*e+Y*(h-.221*e),.012*e,.072*e,OR,LAITON,6)


def lancette(o,d,q,u,l,h,ton=AZUR):
    v=u.cross(Y)
    r=l*.5
    y=h-r*1.396
    a=q+Y*y
    relief(o,q+Y*y*.5,(l,y,.086),ton,VITRE,u)
    cintre(o,a,u,v,r*.022,r*.422,r*.983,.093,ton,VITRE,n=15)
    cintre(o,a+v*.034,u,v,r,r*1.397,.151,.239,IVOIRE,GRÈS,n=13,claveaux=True,cle=.046)
    for k in (-1,1):
        relief(o,q+u*k*(r+.062)+Y*y*.5+v*.043,(.151,y,.238),IVOIRE,GRÈS,u)
        relief(d,q+u*k*r*.53+Y*y*.5+v*.064,(.042,y,.041),OR,LAITON,u)
    relief(o,q+Y*y*.5+v*.068,(.068,y,.081),NOIX,FER,u)
    n=max(1,int(y/.81))
    for j in range(n):
        b=q+Y*(y*j/n)+v*.061
        relief(d,b,(l,.048,.057),NOIX,FER,u)
        for k in (-1,1):
            p=b+u*k*l*.241+Y*y/(2*n)
            etoile(d,p+v*.037,u,Y,min(r*.197,.192),GLACE if (k+j)%3 else LAIT,6,.42,ÉMAIL)
    relief(o,q+v*.049,(l+.527,.174,.391),ARGILE,GRÈS,u)
    disque(d,a+Y*r*.527+v*.063,v,.317*r,.072,LAGON,ÉMAIL,12)
    etoile(d,a+Y*r*.527+v*.104,u,Y,.276*r,LAIT,7)


def arcade(o,c,q,u,l,h,flèche,e,haut,ton=PAILLE):
    """Pleins au-dessus d'un arc. L'intrados et la reprise de charge restent indépendants."""
    v=u.cross(Y)
    r=l*.5
    a=q+Y*h
    cintre(o,a,u,v,r,flèche,.362,e+.24,IVOIRE,GRÈS,n=19,claveaux=True,cle=.087)
    if c is not None:
        cintre(c,a,u,v,r,flèche,.381,e,ton,n=11)
    for k in range(18):
        x,y=k*pi/18,(k+1)*pi/18
        p=a+u*(r*cos(x))+Y*(flèche*sin(x))
        b=a+u*(r*cos(y))+Y*(flèche*sin(y))
        t=q+u*(r*cos(x))+Y*haut
        z=q+u*(r*cos(y))+Y*haut
        for s in (-1,1):
            w=v*e*.5*s
            o.face([p+w,b+w,z+w,t+w],ton,BLOC)
    if c is not None and haut>h+flèche:
        c.bloc(q+Y*((haut+h+flèche)*.5),(l,haut-h-flèche,e),PAILLE,PLEIN,(u,Y,v))


def luminaire(g,o,d,p,u,e=1.):
    v=u.cross(Y)
    q=p+v*.576*e
    o.poutre(p+Y*.394*e,q+Y*.394*e,.073*e,NOIX)
    d.poutre(p-Y*.113*e,q+Y*.391*e,.041*e,BRONZE,FER)
    lanterne(o,q,u,e,"ffdd95",FONCÉ)
    d.fut(q+Y*.237*e,q+Y*.409*e,.016,.018,OR,LAITON,6)
    g.eclairer(q+v*.112,"ffca8d",4.286*e,1.083)
