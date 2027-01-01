"""Outillage des sauniers. Les exemplaires proches partagent la même pose que leur silhouette."""
# ruff: noqa: F403,F405
from lexio_volupta_ouvrage import *
from fabrique_blender import BLOC,corolle
from gradins_blender import gradins,parcours,balustrade
from karluin_rue import caisse,baril
from stachion_marais import roue,filet,banc,poteau
from stachion_auberge import relief,meuble,tasse,registre
from stachion_rues import socle
from voilure_blender import toile_tendue
from lexio_seuil_ombrage import planter,fleurir,poser as orner,BANQUE,FIN
from lexio_seuil_verdia import voiles
import lexio_salines_plan as plan

OUTILS="salines_paniers"
VERRE=("88cacc","73b5bd","95d8cf","81c5b7")
ÉCUME=("ecd2c3","d8aca9","eabab4","e5bcb9","d5908f")
LAVANDE=("ab7eac","c296bb","be749b","9b6890")
FROID="d1e6e1"


def angle(u):return atan2(u.z,u.x)


def parasol(l,p,u,long,larg,h,t,creux=.302):
    """Auvent sur quatre pieds. Le drap descend du côté droit."""
    o,d,c=l.o,l.d,l.c
    v=u.cross(Y)
    for s in (-1,1):
        for k in (-1,1):
            q=p+u*s*(long*.5-.342)+v*k*(larg*.5-.279)
            poteau(o,d,c,q,h-s*.393,t)
            haut=q+Y*(h-s*.393-.163)
            o.poutre(haut-Y*.767,haut-v*k*.786,.079,CHENE,BOIS)
        q=p+u*s*(long*.5-.342)+Y*(h-s*.393-.073)
        o.poutre(q-v*larg*.5,q+v*larg*.5,.135,MIEL,BOIS)
    a=p+Y*(h+.469)-u*(long*.5+.247)
    b=p+Y*(h-.416)+u*(long*.5+.247)
    r=v*(larg*.5+.273)
    toile_tendue(o,a-r,a+r,b+r,b-r,t,SEL,-Y*creux,motif=2,les=7,hauteur=9)
    for k in range(9):
        x=b+r*(2*k/9-1)
        z=x+r*(2/9)
        m=(x+z)*.5-Y*(.194+.139*(k%2))
        d.face([x,z,m],t if k%2 else NACRE,ÉTOFFE)
        disque(d,m,Y,.051,.058,OR,LAITON,6)


def passerelle(l,p,u,a,b,cote,col=CREME):
    """Table plane et rebord mince au droit d'un accès. L'arase est en p."""
    l.bloc(p-Y*.213,(a,.426,b),col,BLOC,u)
    v=u.cross(Y)
    for s in (-1,1):
        m=p+u*s*(a*.5-.617)
        l.o.poutre(m-v*(b*.5-.042)-Y*.595,m+v*(b*.5-.042)-Y*.595,.378,SABLE,GRÈS)
        for t in (-1,1):
            q=m+v*t*(b*.5-.562)
            z=cote(q) if callable(cote) else cote
            if z>=p.y-.56:continue
            l.o.fut(q+Y*(z-p.y-.51),q-Y*.342,.553,.407,SABLE,GRÈS,10,nuance=.127)
            disque(l.o,q-Y*.691,Y,.533,.192,INDIGO,ÉMAIL,10)
            l.c.fut(q+Y*(z-p.y-.315),q-Y*.378,.491,.431,SEL,PLEIN,7)


def garde(l,a,b,col=PETROLE,plein=False):
    return balustrade(l.o,l.c,list(parcours([a,b])),0.,pierre=TUF,metal=col,
                      main=CHENE,colonnes=plein,bornes=True,rythme=3.292)


def repère(l,p,u,k=0):
    v=u.cross(Y)
    ton=(INDIGO,CORAIL,LAGON)[k%3]
    l.fut(p-Y*.081,2.486,.174)
    disque(l.o,p+Y*2.424,Y,.342,.174,ton,ÉMAIL,12)
    disque(l.o,p+Y*2.543,Y,.302,.073,OR,LAITON,12)
    l.lampe(p+Y*2.864,u,1.133,1.04,4.987)
    for s in (-1,1):rosace(l.d,p+Y*1.666+v*s*.174,u*s,Y,.199,ton,n=6)


def récolte(o,d,c,p,u,k):
    """Panier à lattes de deux tons, tamis de récolte ou sel en cône."""
    v=u.cross(Y)
    for i in range(1+k%2):
        t=p+u*(i-.5*(k%2))*.983
        o.fut(t-Y*.098,t+Y*.761,.283,.448,MIEL,BOIS,13,nuance=.113)
        c.fut(t-Y*.087,t+Y*.804,.277,.406,SEL,PLEIN,8)
        for j in range(16):
            m=u*cos(j*pi/8)+v*sin(j*pi/8)
            d.poutre(t+m*.299,t+m*.446+Y*.768,.031,SABLE,BOIS)
        for h in (.172,.598,.783):
            anneau(o,t+Y*h,u,v,.301+.196*h,.033,CHENE,BOIS,14)
        o.fut(t+Y*.741,t+Y*.988,.404,.051,SEL,ROC,9,nuance=.067)
        for j in range(15):
            m=radial(j*2.4)
            r=.083+j*.019
            q=t+m*r+Y*(.991-.57*r)
            d.bloc(q,(.083,.076,.064),FROID if j%2 else NACRE,ROC,equerre(m))
    if k==1:return
    m=p+u*.247+v*.176
    q=m+u*.448+Y*1.711
    o.fut(m,q,.034,.027,CHÂTAIGNE,BOIS,7)
    if k==2:
        relief(o,q,(.969,.153,.046),LAGON,BOIS,v)
        for j in range(11):o.poutre(q+v*(j-5)*.084,q+v*(j-5)*.084+Y*.244,.021,MIEL,BOIS)
    else:
        o.fut(q,q+Y*.176,.12,.246,CHENE,BOIS,9)
        disque(o,q+Y*.179,Y,.223,.022,NACRE,GRÈS,10)


def lapis(o,d,c,p,u,k):
    """Roche en lames, cristaux de sel dans les retraits humides."""
    r=Random(17054+k*511)
    for i in range(3+k):
        t=radial(i*2.4+k)
        b=p+t*(i*.283)
        a=b+t*r.uniform(.039,.341)+Y*(r.uniform(.971,1.527)*(1.-i*.12))
        e=(1.03+.086*k)*(1.-i*.129)
        o.fut(b-Y*1.227,a,e,e*.58,SABLE if k%2 else "ac8775",ROC,8,nuance=.163,angle=.73*i)
        c.fut(b-Y*1.167,a,e*.994,e*.602,SABLE,PLEIN,7)
        o.fut(a-Y*.128,a+Y*.074,e*.691,e*.524,TUF,ROC,8,nuance=.073)
        for j in range(4):
            q=a+radial(j*1.571)*e*.424
            d.bloc(q+Y*.092,(.116,.122,.094),NACRE if j%2 else FROID,ROC,equerre(radial(i+j)))


def herbe(o,d,c,p,u,k):
    r=Random(1457+k*287)
    for i in range(6):
        w=radial(i*2.399+k)
        a=p+w*i*.117-Y*.108
        for j in range(5):
            n=radial(j*2.23)
            b=a+n*r.uniform(.137,.287)+Y*r.uniform(.34,.711)
            o.fut(a,b,.022,.012,"6a9143",TRONC,5)
            for x in (-1,1):feuille(o,a.lerp(b,.418),(b-a)*.49+n*(.216*x),n.cross(Y)*.064,("799841","adb75a","628e65")[k])
            if j%3==0:
                corolle(d,b,X,Z,r.uniform(.066,.103),(LAVANDE[i%4],NACRE,"ed9960")[k],nb=6)


def fabriquer(g):
    for i,procédé in enumerate((récolte,lapis,herbe)):
        for k in range(3):
            nom=("Saunier","GresDuSud","StaticeDuSel")[i]+str(k)
            o=g.lot(OUTILS,nom,modele=True)
            c=g.contact(OUTILS,nom)
            d=g.lot(OUTILS,"Proche"+nom,modele=True)
            procédé(o,d,c,ORIGINE,X,k)
            for a in (o,c,d):a.centre=P((k-1)*6.,0.,i*6.)
            g.ajouter(OUTILS,o,c,d)


def objet(g,nom,q,k,a=0.,e=1.,loin=0):
    n=nom+str(k%3)
    g.pose(OUTILS,n,q,a,e,loin)
    g.pose(OUTILS,"Proche"+n,q,a,e,63)
