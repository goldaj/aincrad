"""Jardins de Suribus. Faïence des rives, agrumes et ombre des treilles."""
from math import tau, pi
from random import Random

from fabrique_blender import (
    Fabrique, point, X, Y, Z, disque, radial, ROOT,
    cintre, feuille, FRUIT, TERRE, ÉMAIL, GRÈS, BOIS, LAITON, TRONC, PLEIN,
)
from karluin_verger import brassee
from karluin_rue import gerbe
from stachion_abords import bloc, support
from stachion_jardins_plan import VARIANTES, implantation, SOL, BANQUE, FIN

VIDE=point(0.,0.,0.)
PLAQUE, PIERRE, CRAIE, BRUN, CHENE="ad795e","d6b990","ffe5bd","553538","855031"
FERME, OR, ARGILE, MER, LAGOON="2d3d47","eba94c","ca613a","326878","32918b"
FRUITS=("ff9023","ffa73b","ffd765","cf4a43","8d447a")
FLEURS=("da4362","ffb339","9d71ee","fff3d3")
VERTS=(("22604c","3f8f63","81ae41"),("446038","80a336","b1b94a"),("205153","327662","58a775"))
BLEUS=(MER,LAGOON,"477ba0","268080","365575")


def fleurs(d,p,r,c,e=1.,n=9):
    for j in range(n):
        u=radial(j*2.39996)
        q=p+u*r.uniform(.033,.276)*e+Y*r.uniform(.156,.554)*e
        d.poutre(p,q,.017*e,VERTS[0][1],TRONC)
        feuille(d,q.lerp(p,.5),u*.238*e+Y*.077*e,u.cross(Y)*.131*e,VERTS[1][j%3])
        d.boule(q,(.083*e,.122*e,.083*e),c,FRUIT,5,3)
        feuille(d,q+Y*.087*e,(u*.12+Y*.088)*e,u.cross(Y)*.121*e,CRAIE)


def aromates(o,d,c,k,r,taille,largeur,haut,eau=False):
    """Jardinière longue ou vasque. Les extrémités ont la même cote de pose."""
    t=BLEUS[k%len(BLEUS)] if eau else (ARGILE,PIERRE,MER)[k%3]
    c.bloc(Y*haut*.5,(taille,haut,largeur),t)
    for y,h,f,col in ((.05,.154,1.,PIERRE),(.097,.152,.977,PLAQUE),(.5*haut,.694*haut,.956,t),
                       (.789*haut,.078,.983,OR),(.921*haut,.166,1.,CRAIE)):
        o.bloc(Y*y,(taille*f,h,largeur*f),col,GRÈS if col in (PIERRE,CRAIE) else ÉMAIL)
    o.bloc(Y*(haut+.042),(taille-.244,.144,largeur-.248),LAGOON if eau else BRUN,ÉMAIL if eau else TERRE)
    for s in (-1,1):
        for j in range(round(taille*1.844)):
            q=Y*haut*.48+Z*s*largeur*.487+X*(j*.507-taille*.5+.507)
            disque(d,q,Z,.138,.059,CRAIE,ÉMAIL,4)
            disque(d,q+Z*s*.032,Z,.072,.054,(MER,ARGILE,OR)[(j+k)%3],ÉMAIL,6)
    return Y*(haut+.115)


def iris(o,d,c,k,r):
    p=aromates(o,d,c,k,r,2.973,1.02,.428,True)
    for i in (-1,0,1):
        q=p+X*(i*.952)+Z*((-1.)**i*.137)
        for j in range(13):
            u=radial(2.4*j)
            t=r.uniform(.375,1.043)
            feuille(o,q+u*.077,u*.329+Y*t,u.cross(Y)*.126,VERTS[k][j%3])
            if not j%5:
                a=q+u*.292+Y*(.911+.056*(k%2))
                o.poutre(q,a,.018,VERTS[k][0],TRONC)
                o.boule(a,(.087,.146,.119),FLEURS[(k+1)%4],FRUIT,6,3)
                for m in (-1,1):
                    feuille(d,a,Y*.128+u*(m*.185),u.cross(Y)*.122,FLEURS[(k+1)%4])
                    feuille(d,a-u*.033,Y*.083-u.cross(Y)*(.146*m),u*.081,CRAIE)
        disque(d,q-Z*.188,Y,.229,.017,VERTS[k][1],ÉMAIL,8)


def laurier(o,d,c,k,r):
    p=aromates(o,d,c,k,r,4.087,1.433,.56+.089*k)
    for j in range(-2,3):
        q=p+X*j*.76
        h=r.uniform(.381,.773)+(.435 if j==0 else .024)
        o.fut(q,q+Y*h,.083,.045,CHENE,TRONC,6)
        o.boule(q+Y*h,(.449,.437,.441),VERTS[k][0],TRONC,7,4,.196)
        brassee(o,q+Y*h,.522,VERTS[k],r,h=.866,nb=14)
        fleurs(d,q+Y*h+Z*.328,r,FLEURS[k],.729,5)
        for m in (-1,1):
            t=q+Y*(h+.298)+Z*m*.162
            o.boule(t,(.127,.128,.145),FLEURS[(k+int(j==0))%4],FRUIT,6,3)


def massif(o,d,c,k,r):
    p=aromates(o,d,c,k,r,4.18,2.651,.363)
    for j in range(-2,3):
        for s in (-1,1):
            q=p+X*j*.76+Z*s*.715
            gerbe(o,q,r,1.351,True,VERTS[k],9)
            fleurs(d,q,r,FLEURS[k],.97,4)
    for j in (-1,0,1):
        q=p+X*(j*1.204)
        h=2.681-abs(j)*.941+k*.44
        o.fut(q,q+Y*h,.184,.073,CHENE,TRONC,8)
        c.fut(q,q+Y*h,.177,.067,CHENE,PLEIN,7)
        for m in range(5):
            t=q+Y*(.394+(h-.442)*m/5.)
            w=.578*(1.-(m/5.)**2)
            o.boule(t,(w,.884*w,w),VERTS[k][m%2],TRONC,7,4)
            brassee(o,t,w*.937,VERTS[k],r,1.073,10)


def ramure(o,d,c,p,h,e,k,r):
    """Branches basses relevées pour dégager le tour du tronc."""
    verts=VERTS[k%3]
    seq=[p,p+Y*h*.33-X*.097,p+Y*h*.61+X*.114,p+Y*h*.899,p+Y*h]
    for objet,n in ((o,9),(c,6)):
        objet.courbe(seq,(.294*e,.204*e,.163*e,.128*e,.043*e),CHENE,TRONC if objet==o else PLEIN,n,lisser=True)
    for j in range(10):
        u=radial(j*2.399+k*.444)
        t=(j+.21)/10
        a=p+Y*h*(.489+.42*t)
        b=p+Y*h*(.713+.416*t)+u*((1.377-.537*t)*e)
        pts=[a,a+u*.438*e+Y*.38,b-u*.311*e-Y*.388,b]
        o.courbe(pts,(.154,.114,.079,.04),BRUN,TRONC,7,lisser=True)
        o.boule(b,(1.061*e,.843*e,1.133*e),verts[j%2],TRONC,8,4,.215)
        brassee(o,b,1.093*e,verts,r,h=.782,nb=19)
        for i in range(4):
            q=b+radial(i*1.917)*e*.791-Y*r.uniform(.326,.793)*e
            d.poutre(b,q,.022,BRUN,TRONC)
            d.boule(q,(.109,.147,.122),FRUITS[(k+j%2)%5],FRUIT,7,4)
            feuille(d,q+Y*.108,u*.277-Y*.034,u.cross(Y)*.109,verts[1])


def figuier(o,d,c,k,r):
    rad=1.437
    for y,h,w,col in ((.074,.167,1.,PLAQUE),(.217,.249,.901,BLEUS[k]),(.382,.14,.95,PIERRE),(.431,.061,.814,BRUN)):
        disque(o,Y*y,Y,rad*w,h,col,GRÈS if col in (PLAQUE,PIERRE) else ÉMAIL,12)
    disque(c,Y*.199,Y,1.357,.493,PIERRE,PLEIN,12)
    ramure(o,d,c,Y*.453,3.776+k*.752,.931,k,r)
    for j in range(10):
        q=Y*.449+radial(j*tau/10)*.866
        gerbe(d,q,r,.921,j%2==0,VERTS[k],8)


def bosquet(o,d,c,k,r):
    # Ilot à deux arbres. Un côté dégage un retour de banc continu.
    q=aromates(o,d,c,k,r,6.237,3.996,.325)
    for s in (-1,1):
        t=q+X*s*1.711+Z*s*.316
        ramure(o,d,c,t,5.793 if s==1 else 4.367,1.047,k+int(s==1),r)
        for i in range(12):
            m=t+radial(i*tau/12.)*1.231
            gerbe(o,m,r,1.258,i%2==0,VERTS[k],8)
            fleurs(d,m,r,FLEURS[k],.794,4)
    for i in (-1,1):
        p=Z*i*2.193
        for s in (-1,1):
            bloc(o,c,p+X*s*1.814+Y*.211,(.271,.444,.648),PIERRE)
        for j in (-1,0,1):
            o.bloc(p+Z*j*.23+Y*.489,(4.784,.117,.208),BRUN if j else CHENE,BOIS)
        c.bloc(p+Y*.472,(4.798,.151,.669),BRUN)
        for s in (-1,1):
            t=p+X*s*2.71
            o.fut(t,t+Y*1.286,.219,.092,MER,ÉMAIL,9)
            disque(d,t+Y*1.117,Y,.168,.061,OR,LAITON,9)


def treille(o,d,c,k,r):
    ton=BLEUS[k]
    for s in (-1,1):
        for f in (-1,1):
            a=X*s*2.54+Z*f*1.197
            support(o,d,c,a,3.274,BRUN)
            q=[a+radial(i*.448)*.199+Y*(i*.19+.268) for i in range(17)]
            d.courbe(q,[.031]*len(q),CHENE,TRONC,5)
        cintre(o,Z*s*1.197+Y*2.321,X,Z,2.427,.823,.151,.182,ton,n=12)
        o.bloc(Z*s*1.197+Y*3.252,(5.868,.196,.232),BRUN,BOIS)
    for j in range(11):
        q=X*(j-5)*.546+Y*3.413
        o.bloc(q,(.148,.154,3.046),CHENE,BOIS)
        for i in (-1,0,1):
            t=q+Z*i*.953+Y*.177
            brassee(o,t,.695,VERTS[k],r,.474,10)
            if (i+j)%3:
                continue
            t=t-Y*.388
            d.poutre(t,t+Y*.319,.036,BRUN)
            for m in range(10):
                a=t+radial(m*2.397)*(.113-.008*m)-Y*m*.041
                d.boule(a,(.089,.091,.088),("b8d058","894260")[k],FRUIT,6,3)
    for j in range(-3,4):
        q=Z*1.184+X*(j*.57)+Y*.65
        o.fut(q-Y*.638,q,.203,.335,ARGILE,TERRE,9)
        gerbe(o,q,r,1.376,True,VERTS[k],9)
    c.bloc(Z*1.184+Y*.327,(4.049,.654,.603),ARGILE)


def espalier(o,d,c,k,r):
    """Petit agrume palissé dans l'épaisseur des bandes de quai."""
    t=(MER,ARGILE)[k]
    for h,e,a,b,col in ((.049,.135,.352,.337,PIERRE),(.357,.537,.263,.421,t),
                        (.659,.134,.436,.43,CRAIE),(.714,.091,.337,.353,BRUN)):
        o.fut(Y*(h-.5*e),Y*(h+.5*e),a,b,col,ÉMAIL if col==t else GRÈS,9)
    disque(c,Y*.365,Y,.424,.743,BRUN,PLEIN,9)
    c.bloc(Y*1.891,(.93,2.344,.121),BRUN,PLEIN)
    o.fut(Y*.739,Y*3.22,.073,.031,CHENE,TRONC,8)
    for s in (-1,1):
        p=X*s*.463
        o.poutre(p*.64+Y*.671,p+Y*2.83,.043,MER,BOIS)
        disque(d,p+Y*2.829,Y,.064,.117,OR,LAITON,8)
        gerbe(d,p*.408+Y*.747,r,.516,True,VERTS[k],7)
        for j in range(5):
            q=Y*(1.053+.437*j)
            z=p*(.766+.034*j)+q+Y*.164
            o.courbe([q,q+p*.573,z],(.031,.029,.017),CHENE,TRONC,6)
            u=VERTS[(k+j)%3]
            brassee(o,z-X*s*.088,.231,u,r,.75,9)
            for i in range(-1,2):
                m=z+X*(s*.081*i)+Z*r.uniform(-.164,.164)-Y*(.068+r.random()*.133)
                o.boule(m,(.066,.093,.069),FRUITS[(i+k+1)%3],FRUIT,6,3)
                feuille(d,m+Y*.076,X*s*.109+Y*.047,Z*.061,u[1])
    for h in (1.142,1.936,2.697):
        o.poutre(Y*h-X*.457,Y*h+X*.457,.036,OR,LAITON)


def construire(racine,nom="JardinsStachion"):
    from stachion_jardins_noria import noria
    g=Fabrique(nom,"stachion",racine)
    poses=implantation(ROOT)
    effectifs={k:0 for k in VARIANTES}
    for i,(famille,nb) in enumerate(VARIANTES.items()):
        recette={"Bosquet":bosquet,"Figuier":figuier,"Laurier":laurier,"Iris":iris,
                 "Treille":treille,"Massif":massif,"Espalier":espalier}[famille]
        for k in range(nb):
            cle="Rive"+famille+str(k)
            o=g.lot(BANQUE,cle,"Jardins",modele=True)
            d=g.lot(FIN,"Proche"+cle,"Faïences",modele=True)
            c=g.contact(BANQUE,cle)
            recette(o,d,c,k,Random(62356+i*1319+k))
            g.ajouter(BANQUE,o,c)
            g.ajouter(FIN,d)
    for famille,x,z,a in poses:
        k=effectifs[famille]%VARIANTES[famille]
        effectifs[famille]+=1
        cle="Rive"+famille+str(k)
        q=point(x,SOL,z)
        g.pose(BANQUE,cle,q,a*pi/2,distance=174 if famille in ("Laurier","Iris") else 0)
        g.pose(FIN,"Proche"+cle,q,a*pi/2,distance=61)
    # Même origine d'édition pour le modèle, son détail et son appui.
    adresses={}
    for objets in g.lots.values():
        for o in objets:
            cle=o.name.removeprefix("Appuis").removeprefix("Proche")
            k=adresses.setdefault(cle,len(adresses))
            o.location=(12*(k%8),-12*(k//8),0.)
    noria(g)
    g.finir(point(744.,4.,-2736.),45.,appuis=[BANQUE])
