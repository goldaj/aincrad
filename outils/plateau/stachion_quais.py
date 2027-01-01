"""Suribus, les deux quais, le pont habité et l'auberge des balcons.

Lecture du tracé V1 en X est, Z sud. La rivière et les rues ont des axes
distincts. Les deux trottoirs portent toute l'emprise de leurs rues, y
compris là où l'axe ouest passe dans le lit réel de la rivière.
"""
from pathlib import Path
from math import atan2, cos, sin, tau, pi, ceil
from random import Random
import json

from fabrique_blender import (
    Fabrique, point, X,Y,Z, equerre, pale, disque, anneau, melange, cintre,
    lanterne, BOIS, FER, LAITON, ÉTOFFE, GRÈS, ÉMAIL, CHAUX, BLOC, TUILE, CUIVRE,
)
from gradins_blender import gradins, balustrade
from quais_blender import quai, garde, franchir
from stachion_auberge import facade, cadre, vitrage, meuble, siege, tasse, registre, bouquet, relief, solide
from stachion_place_ornements import balconniere, vigne
from stachion_place_bati import auvent


DONNEES = Path(__file__).resolve().parents[2]/"docs/cartes/006-v1/donnees"
H = 2.227
O = point(707.,H,-2760.)
U = point(1.,0.,-.064).normalized()
V = U.cross(Y)
CHAMBRE = 5.51
SABLE, CHAUX_CHAUDE, NOIX, MERISIER = "b9ac92", "efd9ab", "573732", "944b36"
CUIVRE_ROUX, BRONZE, NUIT, LAGON = "ad6136", "dfab65", "353640", "287878"
TILLEUL, BRIQUE, JAUNE, VERT = "729350", "a14230", "e8af58", "2c6259"
PIERRE = ("decbab","b8ad96","b8a897","a68e7a","c9b89d")
BANQUE = "fers_suribus"
LUMIERE = "ffac55"


def p(x=0.,y=0.,z=0.):
    return O+U*x+Y*y+V*z


def axe(chemin,z):
    for (a,b),(x,y) in zip(chemin,chemin[1:]):
        if b<=z<=y:
            return a+(z-b)*(x-a)/(y-b)
    raise ValueError(f"Z hors tracé {z}")


def rebord(plan,z,signe):
    r = plan["rues"][32 if signe<0 else 43]["trace"]
    rue = axe(r,min(-2504.,max(-2936.,z)))
    centre = axe(plan["rivieres"][0][1],z)
    # L'axe de la rue a priorité sur la largeur de la nappe. Une dérivation
    # à chaque bout ramène la traversée de la berge vers le terrain sec.
    d = signe*(rue-centre)
    bord = min(11.25,d-4.31)
    for k,t in enumerate((-2905.,-2838.,-2722.,-2653.,-2579.,-2544.)):
        if signe>0 or k%2:
            bord-=2.38*max(0.,1.-abs(z-t)/8.)
    fin = max(-2940.-z,z+2500.,0.)/8.
    bord += max(16.1-bord,0.)*fin
    dos = max(d+3.18,bord+1.78)
    return point(centre+signe*bord,H,z),point(centre+signe*dos,H,z)


def modeles(g):
    r=Random(139)
    def lot(nom):
        return g.lot(BANQUE,nom,modele=True)
    for i,nom in enumerate(("FerRouet","FerJoncs","FerVague")):
        o=lot(nom)
        for y,ep,ton,mat in ((.215,.096,NUIT,FER),(.89,.064,NUIT,FER),(1.016,.134,NOIX,BOIS)):
            relief(o,point(0.,y,0.),(4.,ep,.134),ton,mat)
        for j in range(5):
            q=point(-1.6+j*.8,.552,0.)
            o.fut(q-X*.4-Y*.34,q-X*.4+Y*.47,.041,.046,NUIT,FER,6)
            if i==0:
                anneau(o,q,X,Y,.288,.025,CUIVRE_ROUX,LAITON,14)
                for k in range(3):
                    a=k*pi/3
                    v=Y*cos(a)+X*sin(a)
                    o.poutre(q-v*.256,q+v*.256,.035,NUIT,FER)
                disque(o,q,Z,.065,.09,BRONZE,LAITON,8)
            elif i==1:
                for k in (-1,0,1):
                    h=.309-.11*abs(k)
                    o.fut(q+X*(k*.208)-Y*.342,q+X*(k*.208)+Y*h,.023,.023,NUIT,FER,6)
                    o.boule(q+X*(k*.208)+Y*h,(.062,.081,.062),BRONZE,LAITON,5,3)
            else:
                o.courbe([q+X*(k/10.-.4)+Y*.259*sin(pi*k/4.) for k in range(9)],
                         .041,NUIT,FER,5)
                for s in (-1,1):
                    disque(o,q+X*(s*.208)-Y*(s*.055),Z,.076,.064,BRONZE,LAITON,8)
        relief(o,point(-1.97,.485,0.),(.154,1.091,.161),NUIT,FER)
        disque(o,point(-1.97,1.073,0.),Y,.138,.093,BRONZE,LAITON,8)
        g.ajouter(BANQUE,o)
    o=lot("ReverbereSuribus")
    q=point(0.,0.,0.)
    for bas,haut,a,b,ton,mat in (
            (0.,.244,.274,.25,PIERRE[0],GRÈS),(.215,.843,.189,.139,NUIT,FER),
            (.847,3.54,.088,.054,NUIT,FER),(3.54,3.86,.098,.017,BRONZE,LAITON)):
        o.fut(q+Y*bas,q+Y*haut,a,b,ton,mat,9)
    for y,h in ((.218,.241),(.863,.169),(1.03,.124),(2.73,.124),(3.43,.144)):
        disque(o,q+Y*y,Y,h,.076,BRONZE,LAITON,10)
    o.courbe([q+Z*(j*.116)+Y*(3.52-.145*sin(j*pi/8.)) for j in range(-4,9)],.06,NUIT,FER,7)
    anneau(o,q+Z*.31+Y*3.061,Z,Y,.314,.043,CUIVRE_ROUX,LAITON,19)
    lanterne(o, q+Z*.814+Y*3.021,Z,1.45,LUMIERE)
    lanterne(o, q-Z*.422+Y*3.31,Z,.919,"ffcf83")
    g.ajouter(BANQUE,o)
    for i in range(2):
        o=lot("BacDeRive"+str(i))
        balconniere(o,o,q+Z*.087,X,r,1.39)
        if i:
            vigne(o,o,q+Z*.2,X,r,1.33,4)
        g.ajouter(BANQUE,o)
    for nom,teinte in (("SuspensionRive",LUMIERE),("SuspensionLogis","ffd587")):
        o=lot(nom)
        lanterne(o,q,X,1.,teinte)
        g.ajouter(BANQUE,o)
    o=lot("BagueSuribus")
    disque(o,q,Z,.174,.091,NUIT,FER,12)
    disque(o,q+Z*.076,Z,.086,.117,BRONZE,LAITON,10)
    anneau(o,q+Z*.128-Y*.171,X,Y,.213,.031,NUIT,FER,14)
    g.ajouter(BANQUE,o)


def suspendre(g,q,u,e,interieur=False):
    nom="SuspensionLogis" if interieur else "SuspensionRive"
    g.pose(BANQUE,nom,q,atan2(u.z,u.x),e,distance=95 if interieur else 165)


def bac(g,q,u,l):
    g.pose(BANQUE,"BacDeRive0",q-u.cross(Y)*.087,atan2(u.z,u.x),(l/1.39,1.,1.),distance=115)


def lanterne_quai(g,q,u):
    v=u.cross(Y)
    g.pose(BANQUE,"ReverbereSuribus",q,atan2(u.z,u.x))
    g.eclairer(q+Y*2.99+v*.73,LUMIERE,8.35,2.38,.026)


def les_quais(g,plan):
    r=Random(1906)
    rues=plan["rues"]
    passages=[(-2760.,4.79)]
    passages += [(rues[i]["trace"][0][1],rues[i]["largeur"]*.5+.33) for i in range(28,32)]
    def traverse(q):
        return any(abs(q.z-z)<e for z,e in passages)
    bornes=(-2948,-2860,-2780,-2728,-2660,-2588,-2492)
    modeles(g)
    for j,(bas,haut) in enumerate(zip(bornes,bornes[1:])):
        cle="suribus_berge_"+str(j)
        o=g.lot(cle,"DigueSuribus"+str(j))
        c=g.contact(cle,"DigueSuribus"+str(j))
        stations=set(range(bas,haut+1,4))
        for z,e in passages:
            if bas<z<haut:
                stations={t for t in stations if abs(z-t)>e+1.21}
                stations.update((z-e,z+e))
        for signe in (-1,1):
            profils=[rebord(plan,z,signe) for z in sorted(stations)]
            def rive(a,b):
                u=(b-a).normalized()
                v=u.cross(Y)
                l=(b-a).length
                q=(a+b)*.5
                k=round((q.z+2944.)/4)+signe
                angle=atan2(u.z,u.x)
                # Les intervalles en biais sont subdivisés pour conserver
                # l'échelle de la ferronnerie aux jonctions des passerelles.
                n=max(1,round(l/4.))
                for i in range(n):
                    t=a.lerp(b,(i+.5)/n)
                    g.pose(BANQUE,("FerRouet","FerJoncs","FerVague")[(j+(signe>0)+k//8)%3],
                           t,angle,(l/(4.*n),1.,1.))
                if l>2.42 and k%5==1:
                    lanterne_quai(g,a-.079*v,u)
                elif l>2.86 and k%4==0:
                    g.pose(BANQUE,"BacDeRive"+str(int(k%3==0)),q+v*.11+Y*1.087,angle,distance=95)
                if k%3==1:
                    g.pose(BANQUE,"BagueSuribus",q+v*.145-Y*.61,angle,distance=62)
            quai(o,c,profils,teinte="b4ab97",pierre=PIERRE,fond="6b6960",rng=r,passerelle=traverse,rive=rive)
        g.ajouter(cle,o,c)


def passerelles(g,plan):
    for k,i in enumerate(range(28,32)):
        cle="suribus_passerelle_"+str(i)
        o=g.lot(cle,"PasserelleSuribus"+str(i))
        d=g.lot(cle,"ProchePasserelle"+str(i))
        c=g.contact(cle,"PasserelleSuribus"+str(i))
        rue=plan["rues"][i]
        z=rue["trace"][0][1]
        l=rue["largeur"]*.5+.33
        bois=(k==3)
        couleur=(LAGON,BRIQUE,NUIT,NOIX)[k]
        def tete(s):
            return [rebord(plan,z+l*t,s)[0] for t in (-1,1)]
        a,b=tete(-1),tete(1)
        n=24
        bords=franchir(o,c,a,b,levee=(1.03,.916,1.22,.866)[k],tablier="b49777" if bois else SABLE,
                       pierre=("c3976b","a57759","bc8057") if bois else PIERRE,
                       pile=NOIX if bois else "887562",teinte=couleur,n=n,bois=bois)
        for t,bord in zip((-1,1),bords):
            for j in range(0,n,3):
                q,bout=bord[j],bord[j+3]
                if bois:
                    for m in (-1,1):
                        o.poutre(q+Y*(.56+.31*m),bout+Y*(.56-.31*m),.089,MERISIER,BOIS)
                # Les montants ne sont ajoutés qu'une fois aux transitions.
                for hauteur,ep,ton,mat in ((.17,.155,PIERRE[1],GRÈS),(.914,.044,BRONZE,LAITON),
                                          (1.019,.133,couleur,BOIS)):
                    o.poutre(q+Y*hauteur,bout+Y*hauteur,ep,ton,mat,ep*1.16)
                c.face([q-Y*.083,bout-Y*.083,bout+Y*1.01,q+Y*1.01],NOIX)
                for m in range(1,6):
                    centre=q.lerp(bout,m/6.)
                    if m%2 or bois:
                        d.fut(centre+Y*.23,centre+Y*.898,.033,.024,couleur,FER,6)
                    else:
                        anneau(d,centre+Y*.573,X,Y,.244,.029,couleur,FER,14)
                        disque(d,centre+Y*.573,Z,.089,.092,BRONZE,LAITON,8)
                if j%6==0 and k in (0,3):
                    bac(g,(q+bout)*.5+Z*t*.086+Y*1.12,X*t,1.44)
            for j in range(0,n+1,3):
                q=bord[j]
                u=X*t
                if j in (0,n):
                    lanterne_quai(g,q,u)
                elif j==12 and k==2:
                    lanterne_quai(g,q,u)
                else:
                    o.taille_douce(q+Y*.523,(.222,1.16,.245),couleur,BOIS,coupe=.048)
                    disque(d,q+Y*1.12,Y,.159,.117,BRONZE,LAITON,8)
                if j in (0,n):
                    o.fut(q-Y*2.7,q-Y*.24,.44,.363,PIERRE[1],BLOC,8)
                if k==1 and j in (6,18):
                    anneau(d,q-Z*t*.15+Y*1.36,u,Y,.224,.036,BRONZE,LAITON,12)
                    disque(d,q-Z*t*.15+Y*1.36,Z,.116,.094,couleur,ÉMAIL,8)
                    d.poutre(q+Y*1.13,q-Z*t*.15+Y*1.27,.079,BRONZE,LAITON)
        if k==2:
            # Portique ajouré de la rue du marché.
            for j in (3,21):
                q=(bords[0][j]+bords[1][j])*.5
                for t in (-1,1):
                    a=q+Z*l*t
                    o.taille_douce(a+Y*1.94,(.253,3.88,.254),NUIT,FER,coupe=.058)
                    c.bloc(a+Y*1.94,(.253,3.88,.254),NUIT)
                    disque(d,a+Y*3.59,Y,.208,.16,BRONZE,LAITON,10)
                cintre(o,q+Y*3.63,Z,X,l-.078,1.27,.196,.269,LAGON,CUIVRE,19)
                cintre(d,q+Y*3.66,Z,X,l-.034,1.31,.048,.29,BRONZE,LAITON,19)
                for t in (-1,0,1):
                    a=q+Z*(1.34*t)+Y*(4.34-.31*abs(t))
                    d.fut(a+Y*.29,a+Y*.65,.024,.024,NUIT,FER,5)
                    suspendre(g,a,X,1.18)
        g.ajouter(cle,o,d,c)


def abri(g):
    """Deux haltes au bord de l'eau entre les îlots, hors des débouchés."""
    r=Random(818)
    for i,(x,z) in enumerate(((716.24,-2654.),(713.52,-2585.))):
        cle="suribus_pergola_"+str(i)
        o=g.lot(cle,"AbriSuribus"+str(i))
        c=g.contact(cle,"AbriSuribus"+str(i))
        q=point(x,H,z)
        for s in (-1,1):
            for t in (-1,1):
                a=q+X*1.4*s+Z*3.72*t
                solide(o,c,a+Y*1.646,(.181,3.31,.181),NOIX,BOIS)
                disque(o,a+Y*.138,Y,.254,.284,PIERRE[0],GRÈS,8)
                disque(o,a+Y*2.983,Y,.18,.176,BRONZE,LAITON,8)
                o.poutre(a+Y*2.53,a+Y*3.16-Z*t*.71,.128,NOIX,BOIS)
                vigne(o,o,a+Y*3.157,Z,r,1.47,3)
            o.poutre(q+Y*3.23+X*1.4*s-Z*4.,q+Y*3.23+X*1.4*s+Z*4.,.21,NOIX,BOIS)
            base=q+X*1.04+Z*1.69*s
            meuble(o,c,base,Z,2.38,.437,.596)
            for k in range(3):
                relief(o,base+X*.248+Y*(.59+.157*k),(.087,.113,2.38),LAGON if i else BRIQUE)
            for k in (-1,1):
                o.poutre(base+Z*k+X*.23+Y*.4,base+Z*k+X*.23+Y*.983,.08,NOIX)
            a=q+Z*3.71*s+Y*2.84
            suspendre(g,a,Z,1.33)
            g.eclairer(a,LUMIERE,5.,1.43)
        for j in range(-5,6):
            a=q+Z*.759*j+Y*3.37
            o.poutre(a-X*1.91,a+X*1.91,.146,MERISIER,BOIS)
            if j%2==0:
                vigne(o,o,a-X*1.73,Z,r,1.47,3)
        auvent(o,o,q+X*1.524+Y*3.83,Z,7.44,3.56,LAGON if i else BRIQUE)
        g.ajouter(cle,o,c)


def pont(g):
    cle="arche_habitee"
    o=g.lot(cle,"ArchesDuGuet")
    d=g.lot(cle,"ProcheClefsDuPont")
    c=g.contact(cle,"ArchesDuGuet")
    r=Random(625)
    bords=franchir(o,c,[p(-12.5,.034,t) for t in (-3.,3.)],[p(12.5,.034,t) for t in (-3.,3.)],
                    levee=1.234,tablier="c9b998",pierre=PIERRE,pile="837561",teinte=VERT,n=36)
    # Trois arches montées sur chaque garde-corps. La largeur de 6 m est
    # celle du passage, l'encorbellement du logement gagne sur les joues.
    for s,bord in zip((-1,1),bords):
        for i,(a,b) in enumerate(zip(bord,bord[1:])):
            c.face([a-Y*.067,b-Y*.067,b+Y*1.01,a+Y*1.01],NOIX)
            for h,e,col,mat in ((.33,.494,PIERRE[1],BLOC),(.619,.113,PIERRE[0],GRÈS),
                                (.986,.109,NOIX,BOIS),(.881,.045,BRONZE,LAITON)):
                o.poutre(a+Y*h,b+Y*h,e,col,mat,.217)
            d.fut(a+Y*.582,a+Y*.948,.034,.034,NUIT,FER,6)
            anneau(d,(a+b)*.5+Y*.771,U,Y,.124,.021,BRONZE,LAITON,10)
        for k in range(4):
            x=-12.+8.*k
            q=p(x,0.,s*3.15)
            relief(o,q+Y*2.6,(.972,5.63,.93),"b7a283",BLOC,U,.128)
            c.bloc(q+Y*2.6,(.972,5.63,.93),PIERRE[0],axes=equerre(U))
            if k in (0,3):
                o.fut(q-Y*2.79,q+Y*.046,.89,.73,"806f5a",BLOC,8)
            else:
                o.poutre(q-V*s*.42+Y*.751,q+V*s*.347+Y*2.8,.47,NOIX,BOIS)
            for h,e,col in ((1.24,.495,PIERRE[2]),(1.59,.122,VERT),(2.943,.111,BRONZE),(3.18,.296,PIERRE[0])):
                relief(o,q+Y*h,(1.169,e,1.19),col,GRÈS,U,.083)
            if k<3:
                milieu=q+U*4.+Y*3.275
                cintre(o,milieu,U,V,3.54,1.588,.484,.653,PIERRE[0],GRÈS,17,claveaux=True,cle=.133)
                cintre(o,milieu,U,V,3.478,1.524,.13,.694,NOIX,BOIS,24)
                cintre(d,milieu,U,V,3.51,1.563,.078,.723,BRONZE,LAITON,24)
                for j in range(16):
                    def coin(angle):
                        return milieu+U*(3.92*cos(angle))+Y*(1.9*sin(angle))
                    a,b=coin(j*pi/16),coin((j+1)*pi/16)
                    pts=[a,b,b+Y*(O.y+CHAMBRE-b.y),a+Y*(O.y+CHAMBRE-a.y)]
                    for v in (-.217,.217):
                        o.face([t+V*v for t in pts],"ad916c",BLOC)
                lampe=milieu+Y*.86
                d.fut(lampe+Y*.34,lampe+Y*.78,.035,.035,NUIT,FER,6)
                suspendre(g,lampe,U,1.38)
                g.eclairer(lampe,LUMIERE,5.67,1.74)
                bac(g,q+U*4.+V*s*.491+Y*5.146,U*s,2.38)
                for j in (-1,1):
                    vigne(o,d,q+U*(4.+j*.861)+V*s*.624+Y*5.137,U*s,r,1.421,2)
    for x in (-12.,12.):
        q=p(x,3.27)
        cintre(o,q,V,U,2.68,1.316,.556,.79,PIERRE[1],GRÈS,15,claveaux=True,cle=.086)
        cintre(d,q,V,U,2.65,1.302,.104,.83,VERT,CUIVRE,21)
    # Volée latérale à la pile orientale. Son arrivée en surplomb laisse
    # sous le palier la chaussée entière, y compris au retour vers Stachion.
    bas,haut=p(14.03,0.,-15.98),p(14.03,CHAMBRE,-1.7)
    tr=gradins(o,c,[bas,haut],2.41,teinte="beac8e",socle="7f6d5f",nez=PIERRE[0],bas=None,bord=.089)
    for s in (-1,1):
        balustrade(o,c,tr,s*1.132,pierre=PIERRE[1],metal=NOIX,main=VERT,rythme=2.26)
    for m in (.087,.31,.51,.73):
        q=bas.lerp(haut,m)-Y*.444
        h=q.y-O.y
        if h>.18:
            solide(o,c,q-Y*h*.5,(1.95,h+.147,.621),PIERRE[2],BLOC,U)
            for s in (-1,1):
                o.poutre(q+U*s*.55-Y*.16,q+U*s*.71+V*.736+Y*.311,.181,NOIX)
    solide(o,c,p(14.,CHAMBRE-.174,.289),(3.09,.348,3.978),PIERRE[2],BLOC,U)
    garde(o,c,p(15.49,CHAMBRE,-1.69),p(15.49,CHAMBRE,2.24),NOIX,PIERRE[1],BRONZE)
    garde(o,c,p(12.62,CHAMBRE,2.24),p(15.36,CHAMBRE,2.24),NOIX,PIERRE[1],BRONZE)
    for s in (-1,1):
        q=p(15.37,CHAMBRE,1.889*s+.22)
        solide(o,c,q+Y*1.413,(.183,2.826,.183),NOIX,BOIS,U)
        o.poutre(q+Y*2.096,q+Y*2.916-U*.742,.132,MERISIER)
    auvent(o,d,p(12.49,CHAMBRE+3.09,.28),-V,4.32,3.56,VERT)
    for s in (-1,1):
        lampe=p(12.86,CHAMBRE+2.068,1.56*s)
        suspendre(g,lampe,V,1.21)
        d.poutre(lampe+Y*.398,lampe+Y*.398-U*.427,.066,NUIT,FER)
    g.eclairer(p(14.,CHAMBRE+2.,.28),"ffc77a",5.2,1.63)
    g.ajouter(cle,o,d,c)


def cloison(o,d,c,q,u,longueur,hauteur,portes,ton=CHAUX_CHAUDE):
    """Les cloisons ne traversent jamais la largeur des passages."""
    debut=-longueur/2
    for x,l in sorted(portes):
        bord=x-l*.5
        if bord>debut:
            solide(o,c,q+u*((debut+bord)*.5)+Y*(hauteur*.5),
                   (bord-debut,hauteur,.143),ton,CHAUX,u)
        solide(o,c,q+u*x+Y*((hauteur+2.52)*.5),(l,hauteur-2.52,.143),ton,CHAUX,u)
        for s in (-1,1):
            relief(o,q+u*(x+s*l*.5)+Y*1.28,(.123,2.56,.228),NOIX,BOIS,u)
        relief(o,q+u*x+Y*2.51,(l+.317,.169,.294),MERISIER,BOIS,u)
        relief(d,q+u*x+Y*2.613,(l+.258,.038,.251),BRONZE,LAITON,u)
        debut=x+l*.5
    fin=longueur*.5
    if fin>debut:
        solide(o,c,q+u*((debut+fin)*.5)+Y*(hauteur*.5),(fin-debut,hauteur,.143),ton,CHAUX,u)


def toit(o,d,c,q,u,l,w,hausse,couleur):
    """Toit à double pente, mitres, abouts de chevrons et rives."""
    v=u.cross(Y)
    for s in (-1,1):
        d0=q+v*s*w*.5
        d1=q+Y*hausse
        pts=[d0-u*l*.5,d1-u*l*.5,d1+u*l*.5,d0+u*l*.5]
        for lot in (o,c):
            lot.face(pts,couleur,TUILE,[(0.,0.),(0.,w*.47),(l*.72,w*.47),(l*.72,.0)])
        o.poutre(d0-u*l*.5,d0+u*l*.5,.221,NOIX,BOIS)
        for a in (-1,1):
            f=u*a*l*.5
            o.poutre(d0+f,d1+f,.197,NOIX,BOIS)
        n=ceil(l/1.26)
        for j in range(n):
            x=(j/n-.5)*l
            v0=d0+u*x
            d.poutre(v0,d1+u*x,.081,melange(couleur,1.12),TUILE)
            d.poutre(v0-Y*.139+v*(.21*s),v0-Y*.139-v*s*.98,.136,MERISIER)
        # Les pignons montent jusqu'au faîte.
        f=q+u*(l*.5-.53)*s
        for lot in (o,c):
            lot.face([f-v*(w*.5),f+v*(w*.5),f+Y*hausse],SABLE,CHAUX)
        o.poutre(f-v*w*.5,f+v*w*.5,.217,NOIX,BOIS)
        o.poutre(f,f+Y*hausse,.227,NOIX,BOIS)
        for a in (-1,1):
            o.poutre(f+v*(w*.25*a),f+Y*(hausse*.84),.153,NOIX,BOIS)
    o.poutre(q-u*l*.5+Y*hausse,q+u*l*.5+Y*hausse,.263,BRIQUE,TUILE)


def maison_pont(g):
    cle="maison_suribus"
    o=g.lot(cle,"LogisSurPont")
    d=g.lot(cle,"ProcheLogisSurPont")
    c=g.contact(cle,"LogisSurPont")
    h=CHAMBRE
    def a(x=0.,y=0.,z=0.):
        return p(x,h+y,z)
    solide(o,c,a(y=-.189),(25.08,.378,7.36),NOIX,BOIS,U)
    solide(o,c,a(y=3.658),(25.28,.222,7.39),"c29664",BOIS,U)
    for s in (-1,1):
        q=a(z=s*3.43)
        baies=[(x,1.66,.958,2.597) for x in (-10.66,-7.98,-4.97,-1.69,1.69,4.97,7.98,10.66)]
        facade(o,d,c,o,q,U*s,24.94,3.55,.29,baies,[],True)
        for y in (-.263,.113,2.948,3.53):
            relief(o,q+Y*y+V*s*.178,(25.14,.186,.234),NOIX,BOIS,U)
        for j in range(9):
            b=q+V*s*.19+U*((j-4)*3.096)
            relief(o,b+Y*1.689,(.178,3.92,.236),NOIX,BOIS,U)
            for k in (-1,1):
                o.poutre(b+Y*.736+U*k*.054,b+Y*.211+U*k*.86,.107,MERISIER)
            if j<8:
                o.poutre(b+Y*3.477+U*.078,b+Y*3.+U*1.52,.118,MERISIER)
                o.poutre(b+Y*3.477+U*3.026,b+Y*3.+U*1.52,.118,MERISIER)
                if (j+s)%3==0:
                    bac(g,b+U*1.545+V*s*.317+Y*.773,U*s,1.644)
        # L'entrée du côté de Stachion. À l'opposé une fenêtre dans l'axe du toit.
        portes=[(0.,2.05,0.,2.73)] if s==1 else []
        baies=[(-2.31,1.26,.981,2.53),(2.31,1.26,.981,2.53)] if s==1 else [(0.,2.43,.909,2.53)]
        facade(o,d,c,o,a(12.333*s),-V*s,6.56,3.55,.288,baies,portes,True)
        for k in (-1,1):
            o.poutre(a(12.49*s,.146,k*3.164),a(12.49*s,2.863,k*1.693),.177,NOIX,BOIS)
        for i in range(-4,5):
            q0=a(2.84*i,-.445,3.42*s)
            o.poutre(q0-V*s*.81,q0+V*s*.71,.172,NOIX,BOIS)
            o.poutre(q0-V*s*.057-Y*.536,q0+V*s*.58,.131,MERISIER)
    toit(o,d,c,a(y=3.73),U,26.,8.36,2.42,BRIQUE)
    for x in (-8.53,7.93):
        q=a(x,5.69,-1.46)
        o.bloc(q,(.84,2.14,.756),"a26444",BLOC,equerre(U))
        relief(o,q+Y*1.096,(1.03,.203,.932),PIERRE[0],GRÈS,U)
        o.bloc(q+Y*1.207,(.692,.051,.568),NUIT,FER,equerre(U))
    # Vestibule traversant, enfilade, couloir latéral gauche en entrant.
    for x in (7.51,.49,-6.52):
        cloison(o,d,c,a(x,0.,-.979),V,4.62,3.55,[(.123,1.671)])
    cloison(o,d,c,a(-2.338,0.,1.331),U,19.7,3.55,[(-7.12,1.412),(-.713,1.52),(6.37,1.52)])
    for x in (-9.34,-3.04,4.01,9.78):
        b=a(x)
        o.poutre(b+Y*3.495-V*3.42,b+Y*3.495+V*3.42,.156,NOIX,BOIS)
        d.fut(b+Y*3.13,b+Y*3.43,.031,.031,NUIT,FER,6)
        suspendre(g,b+Y*2.886,U,1.13,True)
        g.eclairer(b+Y*2.68,"ffcf8d",5.18,1.64)
        pale(o,b+Y*.009-V*.737,U,-V,3.76 if x<9 else 2.71,1.65,
             "996c53" if x<4.2 else "33817d",ÉTOFFE)
        for k in (-1,1):
            relief(d,b+Y*.017+V*(.734*k-.737),(3.62 if x<9 else 2.64,.013,.047),BRONZE,ÉTOFFE,U)
    for x,col in ((9.67,LAGON),(3.63,"923f37"),(-3.13,VERT)):
        t=a(x,.0,-2.61)
        haut=meuble(o,c,t,U,2.41,.84,.83)
        registre(d,haut-U*.13,U)
        tasse(d,haut+U*.713,col)
        bouquet(o,d,haut-U*.896,.87)
        siege(o,d,c,t+V*.694+U*.672,U,col)
    # Coffres et couche basse dans la dernière pièce, au-delà de l'enfilade.
    lit=a(-10.452,0.,-2.329)
    solide(o,c,lit+Y*.292,(2.286,.562,1.445),NOIX,BOIS,U)
    relief(o,lit+Y*.629,(2.22,.182,1.404),"efe4c2",ÉTOFFE,U,.043)
    relief(o,lit+Y*.751+U*.386,(1.432,.089,1.43),VERT,ÉTOFFE,U,.037)
    for s in (-1,1):
        relief(o,lit+Y*.789-U*.763+V*s*.34,(.458,.211,.588),"f6e5bb",ÉTOFFE,U,.077)
        relief(d,lit+Y*.8+U*.364+V*s*.576,(1.394,.021,.063),BRONZE,ÉTOFFE,U)
    for x in (-7.759,-4.76,1.46,6.205,8.364):
        t=a(x,.0,.847)
        solide(o,c,t+Y*.271,(.974,.542,.586),MERISIER,BOIS,U)
        relief(o,t+Y*.59,(1.021,.096,.622),NOIX,BOIS,U)
        for k in (-1,1):
            relief(d,t+U*k*.33+Y*.321-V*.304,(.058,.506,.031),BRONZE,LAITON,U)
    for x in (-10.91,-8.029,-5.75,-.313,2.24,5.826):
        q=a(x,1.72,1.423)
        cadre(o,q,U,1.084,1.32,NOIX,.104,.138)
        pale(d,q+V*.043,U,Y,.99,1.211,LAGON if x<0 else MERISIER,ÉTOFFE)
        anneau(d,q+V*.054,U,Y,.338,.034,BRONZE,LAITON,18)
        for j in range(9):
            w=U*cos(j*tau/9)+Y*sin(j*tau/9)
            d.fut(q+V*.068+w*.101,q+V*.068+w*.285,.044,.017,CHAUX_CHAUDE,ÉMAIL,6)
    g.ajouter(cle,o,d,c)


PAS=4.12


def balcon(x=0.,y=0.,z=0.):
    return point(805.+x,H+y,-2880.+z)


def auberge(g):
    """Le rectangle 28 par 19,04 du plan contient l'aile et les balcons.
    Deux volées alternées desservent les quatre niveaux et le toit-terrasse.
    """
    r=Random(615)
    cle="auberge_balcons"
    o=g.lot(cle,"BalconsSuribus")
    d=g.lot(cle,"FersBalcons")
    c=g.contact(cle,"BalconsSuribus")
    for niveau in range(5):
        h=niveau*PAS
        def a(x=0.,y=0.,z=0.):
            return balcon(x,h+y,z)
        if niveau==0:
            solide(o,c,a(y=-.189),(28.,.378,19.04),PIERRE[1],GRÈS)
        else:
            # Aucun panneau de sol ne traverse la cage d'escalier.
            for x1,x2,z1,z2 in ((-14.,14.,-3.54,9.52),(-14.,14.,-9.52,-8.84),
                                (-14.,-5.85,-8.84,-3.54),(5.85,14.,-8.84,-3.54)):
                solide(o,c,a((x1+x2)/2,-.146,(z1+z2)/2),(x2-x1,.292,z2-z1),
                       SABLE if niveau==4 else "bc8757",GRÈS if niveau==4 else BOIS)
            for x in (-5.85,5.85):
                # Le palier ne s'ouvre que sur la ou les volées qui le rejoignent.
                if (niveau%2==1)==(x<0.):
                    garde(o,c,a(x,.0,-8.79),a(x,.0,-3.63),NOIX,PIERRE[0],BRONZE)
                elif niveau==4:
                    garde(o,c,a(x,.0,-8.73),a(x,.0,-6.14),NOIX,PIERRE[0],BRONZE)
        garde(o,c,a(-5.84,.0,-3.61),a(5.84,.0,-3.61),NOIX,PIERRE[0],BRONZE)
        if niveau:
            garde(o,c,a(-13.81,.0,-9.41),a(-13.81,.0,9.4),VERT,PIERRE[0],BRONZE,pas=1.89)
            for s in (-1,1):
                garde(o,c,a(-13.56,.0,s*9.39),a(-8.73,.0,s*9.39),VERT,PIERRE[0],BRONZE)
            for z in (-6.14,2.1,7.17):
                if niveau!=4 or z<0.:
                    bac(g,a(-13.88,1.161,z),Z,1.655)
                    vigne(o,d,a(-14.21,1.15,z+.148),Z,r,1.339,2)
        if niveau==4:
            for z in (-9.342,9.342):
                garde(o,c,a(-8.51,.0,z),a(13.762,.0,z),VERT,PIERRE[1],BRONZE,pas=2.49)
            garde(o,c,a(13.8,.0,-9.16),a(13.8,.0,9.14),VERT,PIERRE[1],BRONZE)
            garde(o,c,a(-5.69,.0,-8.76),a(5.76,.0,-8.76),VERT,PIERRE[0],BRONZE)
            break
        signe=1. if niveau%2==0 else -1.
        z=-7.55 if signe>0 else -4.83
        pied=a(-5.85*signe,0.,z)
        haut=a(5.85*signe,PAS,z)
        tr=gradins(o,c,[pied,haut],2.452,teinte="ad774e",socle=NOIX,nez=PIERRE[0],bas=None,bord=.092)
        for s in (-1,1):
            balustrade(o,c,tr,s*1.168,pierre="795846",metal=NOIX,main=BRONZE,
                       rythme=2.36,colonnes=False,bornes=False)
        # Façade ouverte donnant à l'ouest. Deux passages par étage.
        facade(o,d,c,o,a(-8.636),Z,18.42,3.83,.278,
               [(-6.679,1.46,1.12,3.),(-2.836,1.75,1.1,2.95),(3.91,1.676,1.1,2.95)],
               [(.42,2.563,0.,2.997),(7.13,1.778,0.,2.884)],niveau>0)
        for s in (-1,1):
            q=a(2.6,.0,9.19*s)
            facade(o,d,c,o,q,X*s,22.69,3.83,.269,
                   [(x,1.698,.948,2.825) for x in (-9.,-5.9,-2.14,2.14,5.9,9.)],[],niveau>0)
            for j in range(7):
                x=-8.51+j*3.708
                b=a(x,.0,9.341*s)
                relief(o,b+Y*1.875,(.18,3.909,.192),NOIX)
                if j<6 and niveau:
                    o.poutre(b+Y*.803,b+X*1.771+Y*.113,.113,MERISIER)
                    o.poutre(b+X*3.581+Y*.801,b+X*1.771+Y*.113,.113,MERISIER)
            if niveau in (0,2):
                auvent(o,d,a(-3.23,3.169,9.34*s),X*s,6.32,.945,BRIQUE if s>0 else VERT)
        solide(o,c,a(13.829,1.911),(.327,3.822,18.143),PIERRE[0],CHAUX)
        for iz in range(-2,3):
            vitrage(o,d,a(14.,1.908,iz*3.644),-Z,1.85,1.724,VERT)
        for z in (-9.37,9.37):
            relief(o,a(y=3.919,z=z),(28.021,.312,.267),NOIX)
            relief(d,a(y=3.827,z=z+(.139 if z>0 else -.139)),(27.994,.067,.078),BRONZE,LAITON)
        for x in (-13.886,13.972):
            relief(o,a(x,3.92),(.279,.32,19.157),NOIX)
        for z in (-9.047,-4.58,-1.885,2.655,5.32,9.063):
            q=a(-13.455,0.,z)
            solide(o,c,q+Y*1.932,(.283,3.867,.283),NOIX,BOIS)
            for y,e,t in ((.22,.376,PIERRE[0]),(3.424,.214,TILLEUL),(3.647,.231,PIERRE[0])):
                relief(o,q+Y*y,(.402,e,.402),t,GRÈS)
            o.poutre(q+Y*2.694,q+Y*3.77+X*1.213,.178,NOIX)
            if abs(z)<8.:
                for s in (-1,1):
                    o.poutre(q+Y*2.987,q+Y*3.797+Z*s*.874,.131,NOIX)
            o.poutre(q+Y*3.752-X*.614,q+Y*3.752+X*4.86,.228,MERISIER)
        for x,z in ((-11.28,.434),(-7.117,-5.24),(7.22,-6.31),(-3.82,3.94),(4.83,.39)):
            q=a(x,3.191,z)
            d.fut(q+Y*.302,q+Y*.836,.027,.027,NUIT,FER,6)
            suspendre(g,q,Z,1.264,True)
            g.eclairer(q,LUMIERE,6.51,1.63)
        # Les baies au couchant changent de rythme d'une terrasse à l'autre.
        if niveau==0:
            auvent(o,d,a(-8.86,3.407,.424),Z,3.917,4.981,BRIQUE)
            for s in (-1,1):
                q=a(-13.35,2.536,.42+1.876*s)
                suspendre(g,q,Z,1.279)
                o.poutre(q+Y*.388,q+Y*.831,.056,NUIT,FER)
                g.eclairer(q,LUMIERE,5.43,1.86)
            for z in (-6.67,3.99):
                bac(g,a(-9.24,.878,z),Z,1.861)
            p0=a(-11.28,.018,.42)
            disque(o,p0,Y,1.416,.019,VERT,CUIVRE,36)
            anneau(o,p0+Y*.01,X,Z,1.258,.032,BRONZE,LAITON,36)
            for k in range(9):
                u=Z*sin(tau*k/9)+X*cos(tau*k/9)
                o.fut(p0+Y*.027+u*.284,p0+Y*.027+u*1.116,.053,.015,PIERRE[0],GRÈS,6)
        elif niveau==1:
            for z in (-6.808,6.968):
                auvent(o,d,a(-12.191,3.344,z),Z,3.879,1.864,LAGON)
                for k in (-1,1):
                    o.poutre(a(-12.271,3.333,z+1.617*k),a(-13.367,3.799,z+1.617*k),.079,NOIX)
        else:
            for z in ((-6.846,4.016) if niveau==2 else (.391,7.151)):
                cintre(o,a(-13.455,2.798,z),Z,X,1.996,.843,.159,.217,MERISIER,BOIS,14)
                cintre(d,a(-13.455,2.798,z),Z,X,1.973,.822,.039,.248,BRONZE,LAITON,14)
                suspendre(g,a(-13.459,3.068,z),Z,1.061)
                d.fut(a(-13.459,3.331,z),a(-13.459,3.664,z),.023,.022,NUIT,FER,6)
    # Pignon en retrait au-dessus de l'aile de service. La montée et le
    # belvédère d'angle restent à ciel ouvert.
    h=PAS*4.
    for x in (8.53,13.304):
        for z in (-8.74,.0,8.74):
            solide(o,c,balcon(x,h+1.521,z),(.277,3.042,.277),NOIX,BOIS)
    toit(o,d,c,balcon(10.941,h+3.031),Z,18.997,6.471,1.879,BRIQUE)
    for x in (-13.441,-9.74):
        for z in (-8.946,-5.018,-1.106):
            solide(o,c,balcon(x,h+1.524,z),(.227,3.049,.227),VERT,BOIS)
            o.poutre(balcon(x,h+2.406,z),balcon(x+(1. if x<-11. else -1.),h+3.066,z),.158,NOIX)
    for z in (-8.947,-5.017,-1.102):
        o.poutre(balcon(-13.956,h+3.095,z),balcon(-9.439,h+3.095,z),.146,MERISIER)
    auvent(o,d,balcon(-9.423,h+3.422,-5.),Z,8.51,4.633,"b14b36")
    # Une enseigne au soleil couchant, disque ajouré dans le chêne.
    q=balcon(-14.382,2.616,-1.879)
    o.poutre(q+Y*.858-X*.719,q+Y*.858+X*1.169,.144,NOIX)
    disque(o,q,Z,.647,.147,VERT,CUIVRE,24)
    anneau(o,q,X,Y,.624,.079,BRONZE,LAITON,28)
    for s in (-1,1):
        disque(d,q+Z*.094*s,Z,.254,.067,JAUNE,ÉMAIL,16)
        o.fut(q+X*s*.31+Y*.55,q+X*s*.31+Y*.858,.027,.028,NUIT,FER,6)
        for i in range(9):
            u=X*cos(tau*i/9)+Y*sin(tau*i/9)
            d.fut(q+Z*s*.087+u*.323,q+Z*s*.087+u*.512,.063,.019,JAUNE,LAITON,6)
    g.ajouter(cle,o,d,c)


def salons(g):
    cle="salons_des_balcons"
    o=g.lot(cle,"AccueilDuCouchant")
    c=g.contact(cle,"AccueilDuCouchant")
    d=g.lot(cle,"ProcheAccueilDuCouchant")
    for n in range(5):
        h=n*PAS
        ton=(BRIQUE,LAGON,"807442","993f3f",VERT)[n]
        def a(x=0.,y=0.,z=0.):
            return balcon(x,h+y,z)
        if n<4:
            # L'aile privée reste fermée. Salon, paliers et terrasses sont ouverts.
            solide(o,c,a(9.183,1.918,2.978),(.163,3.83,11.967),"d1b188",CHAUX)
            for i,z in enumerate((-1.15,2.985,7.138)):
                q=a(9.037,1.296,z)
                relief(o,q,(.156,2.618,1.519),NOIX)
                for k in range(-3,4):
                    relief(o,q-X*.095+Z*k*.198,(.071,2.514,.193),MERISIER)
                cadre(o,q-X*.12,Z,1.611,2.632,NOIX,.136,.136)
                for k in (-1,1):
                    relief(o,q-X*.146+Y*k*.766,(.119,.09,1.58),NOIX)
                disque(d,q-X*.208+Z*.497-Y*.19,X,.088,.153,BRONZE,LAITON,9)
                disque(d,q-X*.164+Y*.569,X,.168,.056,ton,ÉMAIL,16)
                for j in range(i+1):
                    disque(d,q-X*.197+Y*.569+Z*(j-.5*i)*.077,X,.026,.037,JAUNE,LAITON,6)
            for x in (-5.146,-.431,4.421):
                relief(o,a(x,3.723,2.699),(.214,.246,12.76),NOIX)
            for x,z in ((-4.869,4.639),(3.715,4.64),(-11.033,-5.24)):
                q=a(x,0.,z)
                long=1.38 if x<-10 else 2.71
                haut=meuble(o,c,q,X,long,.805,1.04)
                bouquet(o,d,haut,.96)
                for s in (-1,1):
                    siege(o,d,c,q+Z*.905*s,X*s,ton)
                    tasse(d,haut+X*.342*s+Z*.24*s,ton)
                    if long>2.:
                        siege(o,d,c,q+X*1.72*s,-Z*s,ton)
                        disque(d,haut+X*.877*s+Y*.022,Y,.214,.034,PIERRE[0],ÉMAIL,14)
            if n==0:
                haut=meuble(o,c,a(3.964,.0,-1.647),X,4.392,1.087,1.057)
                registre(d,haut,X)
                bouquet(o,d,haut+X*1.677)
                tasse(d,haut-X*.87,ton)
            else:
                meuble(o,c,a(1.055,.0,-2.841),X,4.931,.484,.694)
                for k in range(-2,3):
                    relief(o,a(1.055+k*.921,.558,-2.876),(.873,.157,.632),ton,ÉTOFFE,X,.053)
        else:
            for z in (-6.117,-2.953):
                t=meuble(o,c,a(-11.517,.0,z),X,1.539,.81,.816)
                registre(d,t,Z)
                tasse(d,t+X*.534,LAGON)
                siege(o,d,c,a(-10.478,.0,z),-Z,VERT)
            q=a(-12.013,.0,7.863)
            disque(o,q+Y*.009,Y,1.236,.018,VERT,CUIVRE,36)
            anneau(o,q+Y*.024,X,Z,1.116,.035,BRONZE,LAITON,36)
            for k in range(9):
                u=X*cos(tau*k/9)+Z*sin(tau*k/9)
                o.fut(q+Y*.029+u*.284,q+Y*.029+u*.996,.052,.016,JAUNE,LAITON,6)
    g.ajouter(cle,o,d,c)


def construire(racine,nom="QuaisStachion"):
    plan=json.loads((DONNEES/"traces.json").read_text(encoding="utf-8-sig"))
    g=Fabrique(nom,"stachion",racine)
    les_quais(g,plan)
    passerelles(g,plan)
    abri(g)
    pont(g)
    maison_pont(g)
    auberge(g)
    salons(g)
    g.finir(point(718.,4.,-2751.),244.)
