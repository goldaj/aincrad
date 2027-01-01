"""Profils de roche érodée et implantations sur sol triangulé.

Les repères des cinq caps sont pris dans le relief 006. Les rayons, les
cassures et les palettes relèvent de la composition du plateau.
"""
from math import cos,sin,pi,tau
from random import Random

from fabrique_blender import (  # noqa: F401
    Fabrique, point as P, X,Y,Z, radial, equerre, melange, ROC, GRÈS, FER,
    PLEIN, TRONC, TERRE, ÉMAIL, LAITON, FRUIT, CUIVRE, LAMPE, feuille, disque, anneau,
)

CAPS=(
    ("535b71","797985","b8a191","ded6c4"),
    ("643b40","a15d46","cd8864","f5cb92"),
    ("3b5556","627869","98a380","d9d59f"),
    ("3b425b","5b6277","96898c","d6c6b7"),
    ("35445d","52677b","8c98ab","d1c7b9"),
)
GREVES=("735049","af897d","d7b097","f2dcbc")
ROSES=("6a3d3f","954d41","c97556","eeb889")
NACRE=("587f8b","7eb6b4","a5d6c8","ffedce")
BASALTE=("453e4a","62515a","896864","caa589")
MARRON,IVOIRE,OR,CUIVRE_ROUX="713e36","fff4d8","e8af59","b76539"


def pied(r,x,z,ancrage=0.):
    return P(x,r.hauteur(x,z)-ancrage,z)


def plongee(r,p,l,e,u=X,n=9):
    """Descendre la base de l'affleurement sous les triangles périphériques."""
    v=u.cross(Y)
    bord=[p+u*(l*cos(i*tau/n))+v*(e*sin(i*tau/n)) for i in range(n)]
    return min(r.hauteur(k.x,k.z) for k in [p]+bord)-max(.18,l*.123)


class Lot:
    def __init__(self,g,cle,nom):
        self.g,self.cle=g,"talpha_"+cle
        self.o=g.lot(self.cle,"Talpha"+nom)
        self.d=g.lot(self.cle,"ProcheTalpha"+nom)
        self.c=g.contact(self.cle,"Talpha"+nom)
        self.r=Random(60136+sum((j+1)*ord(v) for j,v in enumerate(cle)))

    def finir(self):
        self.g.ajouter(self.cle,self.o,self.d,self.c)

    def peau(self,pts,col,mat=ROC,contact=True):
        self.o.face(pts,col,mat)
        if contact:
            self.c.face(pts,col,PLEIN)


def banc(lot,p,l,e,h,u=X,tons=GREVES,*,couches=None,n=9,lean=.16,contact=True,veine=False):
    """Section irrégulière balayée par niveaux. p est le centre de la base.

    l,e sont des demi-axes en mètres. Chaque couche porte une altitude,
    une dilatation horizontale et l'indice de ton de la face au-dessus.
    """
    r=lot.r
    v=u.cross(Y)
    if couches is None:
        couches=((0.,1.,0),(.137,1.08,1),(.411,.916,2),(.453,.965,1),
                 (.666,.91,2),(.873,.877,2),(1.,.616,3))
    directions=[(j+r.uniform(-.164,.164))*tau/n for j in range(n)]
    axes=[(u*l*cos(a)+v*e*sin(a))*r.uniform(.82,1.073) for a in directions]
    # Même cassure sur toute la hauteur d'une colonne, petites variantes de banc.
    fracture=[r.uniform(-.061,.055) for j in range(n)]
    derive=v*e*r.uniform(-.17,.17)+u*l*lean
    sections=[]
    for j,(t,k,i) in enumerate(couches):
        q=p+Y*t*h+derive*t
        ligne=[q+w*k*r.uniform(.953,1.047)+Y*h*fracture[f]*t for f,w in enumerate(axes)]
        if sections:
            bas=sections[-1]
            for a in range(n):
                b=(a+1)%n
                pts=[bas[b],bas[a],ligne[a],ligne[b]]
                col=melange(tons[couches[j-1][2]],r.uniform(.857,1.17))
                # La triangulation explicite garde les mêmes facettes dans l'export.
                lot.peau(pts[:3],col,contact=contact)
                lot.peau([pts[2],pts[3],pts[0]],melange(col,r.uniform(.907,1.057)),contact=contact)
                if veine and j in (2,4,6) and r.random()<.673:
                    da=(bas[a]-p).normalized()*.022
                    db=(bas[b]-p).normalized()*.022
                    c=bas[a].lerp(ligne[a],.447)+da
                    z=bas[b].lerp(ligne[b],.511)+db
                    lot.d.poutre(c,z,max(.023,h*.0031),tons[3],ROC)
        sections.append(ligne)
    sommet=p+derive+Y*(1.021*h)
    for i in range(n):
        lot.peau([sommet,ligne[(i+1)%n],ligne[i]],melange(tons[-1],r.uniform(.867,1.09)),contact=contact)
    return sommet


def piliers(lot,r,x,z,l,e,h,u=X,tons=GREVES,**options):
    a=pied(r,x,z)
    y=plongee(r,a,l*1.14,e*1.14,u)
    return banc(lot,P(x,y,z),l,e,h+a.y-y,u,tons,**options)


def portique(lot,a,u,l,h,e,tons=GREVES,n=22):
    """Arc d'érosion. L'ellipse intérieure règle l'ouverture de l'abri."""
    v=u.cross(Y)
    r=lot.r
    precedent=None
    for j in range(n+1):
        alpha=pi*j/n
        q=a+u*(cos(alpha)*l)+Y*(h*sin(alpha))
        q+=u*r.uniform(-.06,.06)*l+Y*r.uniform(-.05,.05)*h
        t=a+u*(cos(alpha)*(l+e*1.011))+Y*((h+e*r.uniform(.583,1.211))*sin(alpha))
        t+=u*r.uniform(-.122,.166)*e+Y*r.uniform(-.151,.214)*e
        ligne=[q-v*e*.687,q+v*e*.712,q.lerp(t,.493)+v*e*r.uniform(.746,1.028),
               t+v*e*.649,t-v*e*.567,t.lerp(q,.341)-v*e*r.uniform(.689,.996)]
        if precedent:
            for i,k in enumerate((0,1,2,3,2,1)):
                f=(i+1)%len(ligne)
                lot.peau([precedent[f],ligne[f],ligne[i],precedent[i]],melange(tons[k],r.uniform(.873,1.147)))
        precedent=ligne


def cap(g,r,i):
    lot=Lot(g,"cap_"+str(i),"Cap"+str(i))
    _,_,_,axe=r.plan["massifs"][i]
    (x,z),(b,d)=axe[:2]
    v=P(b-x,0.,d-z).normalized()
    u=Y.cross(v)
    # La masse haute du cap aride recule d'une vingtaine de mètres.
    # Son nez bas garde la cote de carte et laisse voir l'éperon suivant.
    p=P(x,-1.37,z)+v*(23. if i==1 else 0.)
    tons=CAPS[i]
    rr=lot.r
    # Failles d'axes différents et parois dissymétriques selon le secteur.
    hauteurs=((34.,54.,64.,102.,86.,124.,101.),
              (41.,71.,47.,69.,83.,62.,94.),
              (31.,49.,84.,73.,92.,103.,99.),
              (62.,117.,151.,114.,137.,99.,122.),
              (29.,39.,68.,88.,104.,111.,96.))[i]
    for j,(s,h) in enumerate(zip((13.,43.,81.,125.,175.,232.,287.),hauteurs)):
        largeur=(22.,38.,46.,58.,66.,81.,93.)[j]
        t=p+v*s+u*rr.uniform(-.21,.21)*largeur
        banc(lot,t,largeur,26.+j*4.766,h,u,tons,n=14,lean=rr.uniform(-.198,.209),
             couches=((0.,1.,0),(.142,1.144,1),(.29,.952,1),(.319,.94,2),
                      (.344,.992,1),(.552,.828,2),(.598,.851,2),(.856,.683,1),
                      (.927,.494,2),(1.,.473,3)))
        for signe in (-1,1):
            for m in (-1,0,1):
                q=t+u*largeur*signe*rr.uniform(.713,1.093)+v*(m*17.888)
                w=rr.uniform(.196,.387)*largeur
                banc(lot,q,w,rr.uniform(10.633,21.46),h*rr.uniform(.334,.896),u,tons,
                     n=8,lean=rr.uniform(-.48,.411))
    # Les éperons débouchent en eau. Le plus haut au sud-est ouvre une faille.
    for j in range(13):
        signe=(-1)**j
        a=p+u*signe*rr.uniform(9.,44.)+v*rr.uniform(-18.,29.)
        banc(lot,a,rr.uniform(2.34,8.94),rr.uniform(3.434,12.237),
             rr.uniform(4.23,31.61),u,tons,n=7,lean=rr.uniform(-.391,.321))
    if i==1:
        banc(lot,P(x,-1.322,z),6.39,17.48,8.29,u,tons,n=9)
    if i in (0,2,3):
        q=p+u*(49. if i!=2 else -49.)+v*29.
        portique(lot,q,u,20.,32. if i!=3 else 61.,19.658,tons)
    lot.finir()


def construire_caps(g,r):
    for i in range(5):
        cap(g,r,i)
