"""Tripla. Le repère lisible du clocher, la place et la rive hors les murs."""
from math import cos,sin,pi,tau,radians
from random import Random

from fabrique_blender import Fabrique,ROOT
from relief_jeu import Relief
from lexio_ville_atelier import MURS,RUE,VERGER
from lexio_bourgs import bâtir,modèle,revêtir
from lexio_tripla_plan import lire,VILLE,SOL
from lexio_tripla_pierre import *
from karluin_rue import pot,gerbe
from voilure_blender import toile_tendue

REFERENCE=ROOT
CENTRE=point(VILLE[0],SOL,VILLE[1])
HABITS="tripla_emaux"
PLACE="tripla_parvis"


def insignes(g):
    """Cassettes d'émail sur les façades et porte-vent sur les toits bas."""
    for k in range(4):
        o=g.lot(HABITS,"VerriersDuLac"+str(k),modele=True)
        col=PANNEAUX[k]
        relief(o,Z*.132,(1.919,.571,.093),NOIX)
        relief(o,Z*.192,(1.793,.493,.067),col,ÉMAIL)
        for t in (-1,1):
            relief(o,Z*.226+Y*.23*t,(1.856,.027,.039),OR,LAITON)
            for i in range(3):
                q=X*t*(.169+.301*i)+Z*.237
                etoile(o,q,X,Y,.129,LAIT,5+k,.571)
        for t in (-1,1):
            p=X*t*.844+Z*.143-Y*.471
            disque(o,p,Y,.067,.436,BRONZE,LAITON,7)
            o.fut(p-Y*.128,p-Y*.291,.111,.022,OR,LAITON,7)
        g.ajouter(HABITS,o)


def détail(g,i,t,q,k,e):
    if i%4==0 and k not in (2,6,10):
        p=t.decalage((-1)**(i//4)*2.011*e[0],e[2]*5.)
        modèle(g,"Loge",i//4%3,point(p[0],SOL+3.721*e[1],p[1]),t.angle,(e[0],e[1],1.),108)
    s=-1 if i%3==1 else 1
    x,z=t.decalage(s*5.067*e[0],e[2]*4.915)
    g.pose(HABITS,"VerriersDuLac"+str((i+k)%4),point(x,SOL+3.273*e[1],z),t.angle,e,112)


def pavage(o,d,c):
    q=CENTRE+Y*.019
    disque(o,q-Y*.128,Y,35.598,.256,"c9a477",BLOC,112)
    disque(c,q-Y*.128,Y,35.595,.256,GRÈGE,PLEIN,48)
    for i in range(56):
        def p(j,r,y=.005):
            return q+radial((i+j)*tau/56)*r+Y*y
        for k,r,w in ((0,6.176,.497),(1,11.413,.536),(2,25.163,.718),(3,33.746,.666)):
            ton=(JADE,IVOIRE,ARGILE,COBALT)[k]
            o.face([p(t,u) for t,u in ((0.,r),(0.,r+w),(1.,r+w),(1.,r))],ton,ÉMAIL)
            if k!=0:
                d.face([p(.1,r+w*.5,.009),p(.5,r+.037,.009),p(.9,r+w*.5,.009),
                        p(.5,r+w-.037,.009)],IVOIRE if k!=1 else FUMÉE,ÉMAIL)
        if i%2==0:
            o.face([p(0.,6.874),p(.835,11.223),p(1.,11.223)],PAILLE,BLOC)
            d.face([p(0.,12.05),p(.107,24.65),p(.183,24.65)],FUMÉE,GRÈS)
    disque(o,q+Y*.008,Y,6.071,.009,GRÈGE,GRÈS,56)
    for i in range(14):
        a,b,c0=radial(tau*i/14),radial(tau*(i-.5)/14),radial(tau*(i+.5)/14)
        o.face([q+Y*.016+p for p in (a*.989,b*2.778,a*5.794,c0*2.778)],
               LAGON if i%2 else IVOIRE,ÉMAIL)
    # Le repère du portail est à plat. Les rues traversent toute sa largeur.
    u=radial(radians(16.29))
    pale(o,q+Y*.021,u,Y.cross(u),6.,2.,AZUR,ÉMAIL)
    pale(o,q+Y*.025,u,Y.cross(u),5.804,1.832,PAILLE,GRÈS)
    for k in range(-2,3):etoile(d,q+u*k*1.173+Y*.03,u,Y.cross(u),.526,AZUR if k else SANG,7,.59)


def fontaine(o,d,c,q,u):
    v=u.cross(Y)
    disque(c,q+Y*.278,Y,2.284,.618,PAILLE,PLEIN,24)
    disque(o,q+Y*.106,Y,2.432,.221,FUMÉE,GRÈS,24)
    o.fut(q+Y*.211,q+Y*.529,2.119,2.314,JADE,ÉMAIL,24)
    anneau(o,q+Y*.544,u,v,2.214,.139,IVOIRE,GRÈS,32)
    disque(o,q+Y*.547,Y,2.109,.033,LAGON,VITRE,24)
    for i in range(3):
        a=radial(i*tau/3)
        p=q+a*.622
        colonne(o,d,c,p+Y*.363,1.886,.822)
        b=p+Y*2.228+a*.25
        o.fut(p+Y*2.228,b,.113,.076,BRONZE,LAITON)
        d.courbe([b+a*t*.066-Y*(1.68*(t/12)**2) for t in range(13)],
                 .041,"92ced1",VITRE,7,lisser=True)
        anneau(d,b+a*.789-Y*1.658,u,v,.178,.009,"c6ede8",ÉMAIL,13)
    disque(o,q+Y*2.343,Y,1.089,.181,PAILLE,GRÈS,18)
    disque(o,q+Y*2.435,Y,.904,.094,OR,LAITON,18)
    o.fut(q+Y*2.476,q+Y*3.661,.294,.033,JADE,CUIVRE,9)
    for i in range(18):
        t=radial(i*tau/18)
        a=q+t*2.228+Y*.361
        disque(d,a,t,.106,.039,BRONZE,LAITON,9)
        etoile(d,a+t*.029,Y.cross(t),Y,.094,LAIT,7)


def place(g):
    o=g.lot(PLACE,"MedaillonDeTripla")
    d=g.lot(PLACE,"ProcheRefletsArtisans")
    c=g.contact(PLACE,"PlaceDuVerre")
    pavage(o,d,c)
    for i,angle in enumerate((-128.,-76.,-30.,43.,105.,151.)):
        a=radians(angle)
        v=radial(a)
        u=Y.cross(v)
        q=CENTRE+v*(22.613 if i!=5 else 27.927)+Y*.019
        if i==2 or i==5:
            modèle(g,"Vasque",i%3,q,a)
            modèle(g,"Fanal",i%3,q+v*2.816,a)
            continue
        if not i:fontaine(o,d,c,q,u)
        elif i==3:
            modèle(g,"Vasque",1,q,a,.984)
            for j in range(7):
                t=a+j*tau/7
                modèle(g,"Fleurs",j%3,q+radial(t)*1.733,t,.841,52,124)
        else:
            modèle(g,"Treille",i%2,q,a,.921,86)
            for s in (-1,1):modèle(g,"Fanal",i%3,q+v*s*3.959,a)
        for s in (-1,1):
            p=q+u*s*3.452
            modèle(g,"Banc",i%3,p,a if s==1 else a+pi,.907)
            r=Random(i*37+s)
            for t in (-1,1):
                m=p+v*t*1.813
                pot(o,m,.368,.678,AZUR if i%2 else JADE,True)
                disque(c,m+Y*.339,Y,.331,.66,GRÈGE,PLEIN,8)
                gerbe(d,m+Y*.656,r,1.563,n=13)
    g.ajouter(PLACE,o,d,c)


def construire(racine,nom="TriplaLexio"):
    g=Fabrique(nom,"lexio",racine)
    b=lire(REFERENCE)
    insignes(g)
    bâtir(g,b,755,((-2359.,-2689.,24.1),(-2304.,-2590.,16.8)),détail)
    revêtir(g,b,("c9b9a2","c2a887",IVOIRE,JADE))
    place(g)
    import lexio_tripla_eglise as église
    église.construire(g)
    import lexio_tripla_boutique as boutique
    boutique.construire(g)
    import lexio_tripla_etang as lac
    banques=lac.construire(g,Relief(racine,"lexio"))
    for i,o in enumerate(g.lots[HABITS]):o.location=(i*4.,0.,0.)
    g.finir(CENTRE+Y*7.,113.,appuis=[MURS,RUE,VERGER,*banques])
