"""Les trois baobabs, leur marché et l'atelier dans le bois du sud-est.

Blender en arrière-plan. Repère métrique de 003-v1 et axe vertical du jeu.
Les marches habillent le même ruban de pente que les appuis du promeneur.
"""
from pathlib import Path
from math import atan2, cos, sin, tau, pi, ceil
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from sylve_blender import (plan, preparer, livrer, point, Decor, anneau, radial,
    X, Y, Z, V, BOIS, TRONC, LAMPE, LAITON, BLOC, FER, CUIVRE, GRÈS, MOUSSE,
    LIMBE, PETALE, melange, buisson, limbe, houppier, lanterne, branche)
from maillage import GRAVURE, VITRE, ÉTOFFE, ÉMAIL, TERRE, FRUIT

BOIS_MIEL = "bc8151"
BOIS_OMBRE = "613826"
OR = "e9ad53"
VERT = "24786c"
BLEU = "235469"
RIVE = "77462d"
PLAZA = point(780,12,1840)
TRONCS = [point(x,12,z) for x,z in [(780,1796),(821,1866),(739,1866)]]


def disque(o, p, v, rayon, ep, ton, mat, n=20):
    o.fut(p-v*ep*.5,p+v*ep*.5,rayon,rayon,ton,mat,n)


def appui(g,p,dim,v=Z):
    g.contact.bloc(p,dim,"777777",axes=(Y.cross(v),Y,v))


def frise(o,p,v,w,h,ton,mat=ÉTOFFE):
    """About d'une toile dentelée, bordé d'une bande d'or."""
    u=Y.cross(v)
    for i in range(7):
        a,b=p+u*(i/7-.5)*w,p+u*((i+1)/7-.5)*w
        m=a.lerp(b,.5)-Y*h
        col=ton if i%2==0 else melange(ton,1.26)
        o.face([a,m,b],col,mat)
        o.face([a,m,m+Y*.072,a+Y*.072],OR,mat)
        o.face([m,b,b+Y*.072,m+Y*.072],OR,mat)


def oeil(o,p,v,r,verre="ffcd6d",luxe=True):
    u=Y.cross(v)
    disque(o,p-v*.068,v,r*1.23,.235,BOIS_OMBRE,BOIS,24)
    disque(o,p+v*.061,v,r,.035,verre,LAMPE,24)
    anneau(o,p+v*.123,u,Y,r*1.066,.084*r,OR,LAITON,24)
    for a in range(3 if luxe else 2):
        t=a*pi/(3 if luxe else 2)
        d=(u*cos(t)+Y*sin(t))*r
        o.poutre(p-d+v*.109,p+d+v*.109,.073*r,RIVE,BOIS)
    if luxe:
        anneau(o,p+v*.152,u,Y,r*.437,.035*r,OR,LAITON,16)
        disque(o,p+v*.136,v,r*.171,.09,"aef8e7",GRAVURE,8)


def chapiteau(o,p,v,w,d,couleur):
    """Arêtier cintré, écailles de cuivre et consoles en éventail."""
    u=Y.cross(v)
    axe=(u,Y,v)
    for s in (-1,1):
        a=p+u*s*(w*.43)
        o.poutre(a-v*d*.39-Y*.88,a+v*d*.4,.162,RIVE,BOIS)
        o.poutre(a-v*d*.5,a+v*d*.5,.204,BOIS_MIEL,BOIS)
    for j in range(9):
        a,b=(j/9-.5)*w,((j+1)/9-.5)*w
        col=melange(couleur,(.85,1.03,1.13)[j%3])
        for i in range(4):
            q=p+v*d*(i*.25-.5)+Y*(.063*(4-i)**2)
            t=p+v*d*(i*.25-.25)+Y*(.063*(3-i)**2)
            o.face([q+u*a,t+u*a,t+u*b,q+u*b],col,ÉTOFFE)
            if j in (0,8):
                x=u*(a if j==0 else b)
                o.poutre(q+x,t+x,.115,OR,LAITON)
    frise(o,p+v*(d*.5),v,w,.32,couleur)
    o.bloc(p+v*d*.5,(w+.14,.119,.095),OR,LAITON,axe)


def panier(o,p,r,g,fruits=True):
    o.fut(p,p+Y*r*.91,r*.75,r,"bf874d",BOIS,12)
    for k in (.24,.59,.87):
        anneau(o,p+Y*k*r,X,Z,r*(.77+.27*k),.032,"8b522d",TRONC,12)
    if fruits:
        col=g.r.choice(["d44f31","e7ac32","99b043"])
        for j in range(9):
            b=p+radial(j*2.39)*r*(.7 if j<6 else .27)+Y*r*(.91 if j<6 else 1.28)
            o.boule(b,(r*.31,r*.37,r*.31),melange(col,g.r.uniform(.76,1.12)),FRUIT,6,3)
            if j>=6: limbe(o,b+Y*r*.25,Y*r*.41+X*r*.233,Z*r*.122,"608b37")


def etal(g,o,p,v,teinte,i,contact=True):
    u=Y.cross(v)
    axe=(u,Y,v)
    w=4.4
    o.bloc(p-v*1.18+Y*1.53,(w+.22,3.55,.14),RIVE,BOIS,axe)
    for j in range(9):
        o.bloc(p-v*1.084+Y*1.632+u*((j-4)*.485),(.478,3.264,.09),
               melange(BOIS_MIEL,.72+.17*sin(j+i)),BOIS,axe)
    for s in [-1,1]:
        a=p+u*s*2.11
        o.fut(a-Y*.09,a+Y*2.89,.121,.137,BOIS_OMBRE,BOIS,9)
        for h in (.25,2.1,2.63): disque(o,a+Y*h,Y,.166,.126,OR,LAITON,8)
        if s==1: lanterne(o,a+v*.26+Y*1.48,.93)
    for h in (.66,1.52,2.29):
        o.bloc(p-v*.855+Y*h,(4.29,.129,.44),"985934",BOIS,axe)
        for j in range(-4,5):
            a=p-v*.836+u*(j*.398)+Y*(h+.065)
            if i%3==0:
                o.bloc(a+Y*.154,(.361,.298,.301),[teinte,"a5664e","678864"][(j+i)%3],ÉTOFFE,axe)
                o.bloc(a+Y*.154,(.054,.302,.317),"e8bb7e",ÉTOFFE,axe)
            else:
                col=["bec68c","cb7743","6ca49c","96624d","deb668"][(j+i)%5]
                o.fut(a,a+Y*.236,.092,.139,col,ÉMAIL,7)
                o.fut(a+Y*.236,a+Y*.327,.139,.054,col,ÉMAIL,7)
                disque(o,a+Y*.339,Y,.064,.038,OR,LAITON,7)
    q=p+v*.443
    o.bloc(q+Y*.503,(4.06,1.006,.95),BOIS_OMBRE,BOIS,axe)
    for j in range(11):
        o.bloc(q+v*.493+u*(j-5)*.362+Y*.512,(.354,.86,.066),
               melange(teinte,1.+.11*cos(j)),BOIS,axe)
    for h in (.115,.95):
        o.bloc(q+Y*h,(4.27,.138,1.153),BOIS_MIEL,BOIS,axe)
    for j in range(4):
        b=q+Y*1.026+u*(j-1.5)*.943
        if j==0 or i%3==1:
            panier(o,b,.33,g)
        else:
            for k in range(3):
                o.bloc(b+Y*(.086+k*.161),(.654,.16,.705),
                       [teinte,"e7ba77","567785"][k],ÉTOFFE,axe)
                o.bloc(b+Y*(.086+k*.161),(.116,.17,.718),"f3ca85",ÉTOFFE,axe)
    chapiteau(o,p+Y*2.675,v,4.89,2.71,teinte)
    if contact: appui(g,p+Y*.63,(4.4,1.42,2.04),v)


def arche(g,o,p,v,w,h,ton,portail=False):
    """Deux montants s'entrelacent au-dessus du passage, l'axe reste libre."""
    u=Y.cross(v)
    axe=(u,Y,v)
    for s in (-1,1):
        q=p+u*(w*.5+.43)*s
        o.fut(q-Y*.27,q+Y*h,.56,.342,BOIS_OMBRE,TRONC,9)
        for j,(y,r) in enumerate([(0,.79),(.34,.69),(.687,.53),(h-.47,.676),(h,.83)]):
            o.fut(q+Y*(y-.016),q+Y*(y+.274),r,r*.874,
                  "d9ba84" if j<2 else OR,GRÈS if j<2 else LAITON,8)
        appui(g,q+Y*h*.5,(1.13,h,1.17),v)
        for k in (-1,1):
            t=q+v*.345*k
            o.courbe([t+Y*.58,t+u*.36*s+Y*h*.47,t-u*.11*s+Y*h*.72,
                 t-u*.13*w*s+Y*h*.91,p+v*.345*k+Y*(h+.61)],
                 [.15,.193,.206,.18,.13],ton,BOIS,8,lisser=True)
            o.poutre(t+Y*1.866,t+v*.493*k+Y*1.866,.137,OR,LAITON)
            lanterne(o,t+v*.363*k+Y*1.91,1.36,"b0ffe4" if portail else "ffe8b1")
            if portail:
                for j in range(6):
                    a=t+Y*(1.15+j*.53)+u*s*.21
                    d=u*s*(1.44-.108*j)+Y*(1.1+.19*j)
                    limbe(o,a,d,Y*.432-u*s*.23,melange(ton,.85+j*.18))
                    o.poutre(a,a+d,.055,OR,LAITON)
        if not portail:
            for j in range(13):
                buisson(o,q+u*s*g.r.uniform(.77,3.65)+v*g.r.uniform(-1.6,1.6),g.r.uniform(.45,1.31),g.r,ton,7,j%4==0)
    if portail:
        # Deux croissants unis par un cristal suspendu, et un anneau au sol.
        centre=p+Y*(h+.52)
        for s in (-1,1):
            anneau(o,centre+v*.22*s,u,Y,2.32,.132,OR,LAITON,32)
            anneau(o,centre+v*.25*s,u,Y,1.95,.072,"83efcf",LAMPE,32)
            for i in range(12):
                a=tau*i/12
                b=centre+(u*cos(a)+Y*sin(a))*2.14+v*.236*s
                o.boule(b,(.14,.161,.14),"f4dfa1",LAMPE,6,3)
        o.fut(centre-Y*1.89,centre+Y*.21,.014,.85,"327da6",GRAVURE,7)
        o.fut(centre+Y*.21,centre+Y*1.83,.85,.014,"a8ffed",GRAVURE,7)
        o.bloc(p+Y*h,(w+2.6,.322,.626),ton,BOIS,axe)
        for rad in (4.38,4.81,5.15,7.23,7.45):
            anneau(o,p+Y*.026,X,Z,rad,.041,OR if rad>4.5 else "6ed5b9",LAITON,64)
        for i in range(24):
            d=radial(tau*i/24)
            t=d.cross(Y)
            q=p+Y*.032+d*5.25
            limbe(o,q,d*(1.74 if i%2==0 else .927),t*.217,ton,ÉMAIL)
    else:
        o.bloc(p+Y*h,(w+3.46,.425,1.18),RIVE,BOIS,axe)
        for k in (-1,1):
            chapiteau(o,p+Y*(h+.14)+v*k*1.03,v*k,w+4.,2.06,ton)
            oeil(o,p+Y*h+v*k*1.37,v*k,.84,"ffdb8d")
        for j in range(9):
            q=p+Y*(h+1.23)+u*((j-4)*.316)
            o.fut(q,q+Y*(.62+1.633*sin(pi*j/8)),.13,.004,OR,LAITON,6)


def bande(o,centre,ri,re,h,a,b,ton,mat=BOIS):
    u,v=radial(a),radial(b)
    q=centre+Y*h
    o.face([q+u*ri,q+v*ri,q+v*re,q+u*re],ton,mat)


def paroi(o,p,r,a,b,h0,h1,ton,mat=BOIS):
    u,v=radial(a)*r,radial(b)*r
    o.face([p+u+Y*h0,p+u+Y*h1,p+v+Y*h1,p+v+Y*h0],ton,mat)


def enseigne(o,p,v,col,atelier=False):
    """Chaînettes, traverses et piges. La plaque se décroche entre les deux yeux."""
    u=Y.cross(v)
    axe=(u,Y,v)
    for s in (-1,1):
        a=p+u*.44*s
        o.bloc(a-v*.118+Y*.521,(.108,.115,.41),BOIS_OMBRE,BOIS,axe)
        anneau(o,a+Y*.459,u,Y,.073,.018,OR,LAITON,10)
        anneau(o,a+Y*.364,v,Y,.067,.017,RIVE,FER,10)
    o.taille_douce(p,(1.314,.656,.137),RIVE,BOIS,axe,coupe=.036)
    o.bloc(p+v*.071,(1.163,.517,.028),col,ÉMAIL,axe)
    q=p+v*.102
    if atelier:
        for i in [-1,1]:
            o.poutre(q-u*.224*i-Y*.164,q+u*.188*i+Y*.143,.055,"ffda87",LAITON)
        o.poutre(q-u*.318+Y*.021,q-u*.118+Y*.239,.109,OR,LAITON)
        anneau(o,q+u*.328,v.cross(Y),Y,.109,.024,OR,LAITON,12)
        for k in (-1,1):
            o.boule(q+u*.51*k,(.043,.043,.043),"ffde90",LAMPE,6,3)
    else:
        for i in (-1,0,1):
            a=q+u*i*.248-Y*.179
            limbe(o,a,Y*.355+u*i*.17,u*.112,"ffda8b",LAITON)


def huis(o,p,v,col,atelier=False):
    u=Y.cross(v)
    axe=(u,Y,v)
    w=1.48 if atelier else 1.94
    o.bloc(p+Y*1.082,(w+.27,2.38,.191),BOIS_OMBRE,BOIS,axe)
    for j in range(7):
        a=p+u*w*(j-3)/7.+Y*1.11+v*.119
        o.bloc(a,(w/7.-.008,2.22,.093),melange(col,.841+.213*cos(j)),BOIS,axe)
    for s in (-1,1):
        a=p+u*s*(w*.5+.09)
        o.fut(a,a+Y*2.35,.116,.087,BOIS_MIEL,BOIS,8)
        for h in (.18,2.031):
            disque(o,a+Y*h,Y,.133,.093,OR,LAITON,8)
    for h in (.17,1.71,2.14):
        o.bloc(p+Y*h+v*.196,(w+.07,.105,.055),BOIS_OMBRE,BOIS,axe)
        for s in (-1,1):
            disque(o,p+Y*h+v*.23+u*(w*.5-.083)*s,v,.033,.024,OR,LAITON,6)
    anneau(o,p+v*.21-u*.441+Y*1.19,u,Y,.091,.022,OR,LAITON,14)
    disque(o,p+v*.189-u*.441+Y*1.279,v,.063,.109,OR,LAITON,8)
    oeil(o,p+Y*1.448+v*.206,v,.186,"ffe28b")
    o.bloc(p+Y*2.366,(w+.591,.13,.379),BOIS_MIEL,BOIS,axe)
    enseigne(o,p+Y*2.704+v*.327,v,col,atelier)
    if atelier:
        oeil(o,p+u*2.107+Y*1.619+v*.14,v,.764,"fff2aa")
        o.bloc(p+u*2.107+Y*.671+v*.124,(1.81,.129,.45),RIVE,BOIS,axe)
        lanterne(o,p+u*1.468+v*.235+Y*.737,.657)
        for i in range(4):
            q=p+u*(2.013+i*.216)+v*.269+Y*.73
            o.fut(q,q+Y*.242,.101,.072,"82ada1",ÉMAIL,8)


def acces(k):
    """Ouvertures des troncs, dans la direction exacte d'un tablier."""
    return [(TRONCS[j]-TRONCS[k]).normalized() for j in ([1,2] if k==0 else [0])]


def arcade(g,o,p,v,teinte):
    u=Y.cross(v)
    q=p+Y*21.+v*14.506
    for s in (-1,1):
        t=q+u*s*1.691
        o.bloc(t+Y*1.91,(.391,4.24,2.788),RIVE,BOIS,(u,Y,v))
        appui(g,t+Y*1.91,(.38,4.,2.937),v)
        for h in (.28,3.126):
            o.bloc(t+Y*h,(.509,.14,2.908),OR,LAITON,(u,Y,v))
        a=t+Y*2.813+v*1.642
        o.poutre(a-v*.671,a,.089,OR,LAITON)
        lanterne(o,a-Y*.773,1.067)
    o.bloc(q+Y*3.764,(5.36,.569,3.43),teinte,BOIS,(u,Y,v))
    o.bloc(q+Y*3.492,(4.67,.093,3.147),OR,LAITON,(u,Y,v))
    for j in range(3):
        t=q+Y*3.794+v*1.74+u*(j-1)*.52
        disque(o,t,v,.149,.063,"ffd98e",LAMPE,8)
    # Fermer l'intervalle de l'écorce entre l'arcade et la menuiserie.
    for s in (-1,1):
        o.bloc(q+Y*1.89+u*(s*2.76),(2.134,3.824,.692),BOIS_MIEL,BOIS,(u,Y,v))
        appui(g,q+Y*1.89+u*(s*2.76),(2.118,3.824,.716),v)


def bel_etage(g,p):
    """Une loggia au-dessus du marché relie les passerelles par le nord."""
    o=g.lot("Loggia")
    q=p+Y*21.
    disque(o,q-Y*.165,Y,14.89,.33,"cb8e53",BOIS,96)
    disque(g.contact,q-Y*.151,Y,14.91,.302,"777777",BLOC,96)
    disque(o,q+Y*4.039,Y,14.511,.317,BOIS_OMBRE,BOIS,64)
    for i in range(12):
        anneau(o,q+Y*.018,X,Z,1.77+i*1.036,.022,OR if i%3==0 else RIVE,LAITON if i%3==0 else BOIS,64)
    for i in range(24):
        d=radial(pi/2+tau*i/24)
        u=Y.cross(d)
        o.poutre(q+Y*3.747+d*.68,q+Y*3.747+d*14.1,.183,RIVE,BOIS)
        if i not in (2,22):
            a=q+d*13.942
            o.fut(a,a+Y*3.922,.252,.175,BOIS_OMBRE,TRONC,8)
            for h in (.21,1.117,3.416): disque(o,a+Y*h,Y,.291,.122,OR,LAITON,8)
            if i%3==0:
                t=a-d*.864+Y*2.95+u*1.104
                o.poutre(t,t+d*.944,.082,OR,LAITON)
                lanterne(o,t-Y*.982,1.363)
        if 3<=i<=21:
            t=q+d*13.451
            o.bloc(t+Y*1.872,(3.63,4.064,.356),melange(BOIS_MIEL,.937+.085*cos(i)),BOIS,(u,Y,d))
            appui(g,t+Y*1.872,(3.63,4.064,.356),d)
            oeil(o,t-d*.229+Y*1.97,-d,.638,"77c5ac" if i%3 else "ffcf75",False)
            for s in (-1,1):
                pied=t-d*.263+u*1.607*s
                o.fut(pied,pied+Y*3.797,.131,.118,RIVE,TRONC,8)
                for h in (.923,3.124): disque(o,pied+Y*h,Y,.186,.095,OR,LAITON,8)
                o.poutre(pied+Y*2.81,pied-u*.937*s+Y*3.763,.134,BOIS_OMBRE,BOIS)
            if i%3==0:
                t-=d*1.24
                o.bloc(t+Y*.297,(2.568,.594,.883),VERT,BOIS,(u,Y,d))
                appui(g,t+Y*.297,(2.568,.594,.883),d)
                o.bloc(t+Y*.617,(2.711,.114,1.008),BOIS_MIEL,BOIS,(u,Y,d))
                o.bloc(t+Y*.403,(2.614,.055,.954),OR,LAITON,(u,Y,d))
            elif i%3==1:
                t-=d*.747
                o.fut(t,t+Y*.917,.281,.508,VERT,ÉMAIL,9)
                disque(o,t+Y*.927,Y,.536,.119,OR,LAITON,10)
                appui(g,t+Y*.461,(.918,.922,.918),d)
                for j in range(13):
                    a=radial(j*2.391+i)
                    limbe(o,t+Y*.936,a*.743+Y*(1.217-j*.073),Y.cross(a)*.187,
                          "b5bc49" if j%3 else "6b9b37")
                    if j%4==0:
                        o.boule(t+Y*1.511+a*.309,(.133,.182,.128),"dc7142",PETALE,7,4)
    # Le balcon ouvert donne sur la rosace de la place.
    for i in range(8):
        a,b=radial(pi/2+(i-4)*.105),radial(pi/2+(i-3)*.105)
        x,y=q+a*14.191,q+b*14.191
        for h in (.135,.42,.702,1.103):
            o.poutre(x+Y*h,y+Y*h,.119 if h>1. else .069,VERT if h>.5 else OR,BOIS if h>.5 else LAITON)
        o.fut(x,x+Y*1.217,.119,.078,RIVE,BOIS,7)
        g.contact.face([x,y,y+Y*1.1,x+Y*1.1],"777777",BLOC)
    # Les anneaux et les graines restent au centre, à l'écart de la traversée.
    o.fut(q,q+Y*.67,2.36,2.18,"87532f",BOIS,24)
    disque(g.contact,q+Y*.361,Y,2.33,.722,"777777",BLOC,28)
    for h in (.17,.663): disque(o,q+Y*h,Y,2.365,.086,OR,LAITON,32)
    o.fut(q+Y*.693,q+Y*1.272,.634,.24,"2c705e",ÉMAIL,16)
    disque(o,q+Y*1.247,Y,.493,.122,OR,LAITON,18)
    disque(g.contact,q+Y*1.581,Y,1.6,1.811,"777777",BLOC,24)
    c=q+Y*2.052
    o.boule(c,(.723,.881,.723),"78f3b4",GRAVURE,18,9)
    for i in range(4):
        u=radial(.786*i)
        d=Y.cross(u)
        v=(Y+d*(i-1.5)).normalized()
        r=1.156+i*.207
        anneau(o,c,u,v,r,.042,OR,LAITON,48)
        for j in range(3):
            a=i+j*tau/3.
            t=c+r*(u*cos(a)+v*sin(a))
            o.boule(t,(.136,.16,.136),"ffd187",LAMPE,10,5)
            limbe(o,t,v*.44+u*.284,d*.167,"77bb59")


def galerie(g,p,j,origine,k):
    o=g.lot(("GalerieAtelier%d" if k==1 else "GalerieEchoppes%d")%j)
    h=j*4.2
    for i in range(72):
        a,b=origine+tau*i/72,origine+tau*(i+1)/72
        ton=melange(BOIS_MIEL,.891+.139*sin(i*.972))
        bande(o,p,4.061,14.407,h,a,b,ton)
        bande(o,p,4.061,14.407,h-.25,a,b,BOIS_OMBRE)
        paroi(o,p,4.061,a,b,h-.257,h,RIVE)
        bande(g.contact,p,4.041,14.54,h,a,b,"777777",BLOC)
        if i not in (0,1,2,3,68,69,70,71):
            u,v=radial(a),radial(b)
            q=p+Y*h
            if i%2==0:
                o.fut(q+u*4.207,q+u*4.207+Y*1.02,.08,.063,BOIS_OMBRE,BOIS,7)
                disque(o,q+u*4.207+Y*.746,Y,.093,.092,OR,LAITON,8)
            for y in (.22,.55,1.02):
                o.poutre(q+u*4.207+Y*y,q+v*4.207+Y*y,.092 if y!=1.02 else .135,BOIS_MIEL,BOIS)
            paroi(g.contact,p,4.207,a,b,h,h+1.047,"777777",BLOC)
        if i%6==0:
            q=p+Y*(h-.41)+radial(a)*4.14
            o.poutre(q,p+Y*(h-.46)+radial(a)*14.368,.198,RIVE,BOIS)
    for cerne in range(15):
        r=4.62+cerne*.61
        col=melange("865330",.88+.149*cos(cerne*2.79))
        anneau(o,p+Y*(h+.008),X,Z,r,.012+(.011 if cerne%4==0 else .0),col,BOIS,64)
    for i in range(12):
        a=origine+tau*i/12
        v=radial(a)
        q=p+v*12.614+Y*h
        u=Y.cross(-v)
        axe=(u,Y,-v)
        ton=[VERT,"835144","a86339",BLEU][(i+j+3*(k-1))%4]
        if j==5 and v.dot(acces(k)[0])>.978:
            # La menuiserie est centrée au droit du pont.
            continue
        o.bloc(q+Y*1.97,(6.87,4.226,.306),melange("9d663b",.95+.107*cos(a)),BOIS,axe)
        appui(g,q+Y*1.97,(6.87,4.226,.326),-v)
        for y in (.29,3.54):
            o.bloc(q-v*.237+Y*y,(6.91,.198,.171),BOIS_OMBRE,BOIS,axe)
        a=q+u*3.22-v*.177
        o.fut(a,a+Y*4.23,.246,.21,RIVE,TRONC,9)
        disque(o,a+Y*3.23,Y,.295,.176,OR,LAITON)
        if j==2 and i==0 and k==1:
            huis(o,q-v*.204,-v,VERT,True)
            o.poutre(q-v*.156+Y*1.47-u*1.534,q-v*.624+Y*1.47-u*1.534,.124,OR,LAITON)
            lanterne(o,q-v*.58+Y*1.53-u*1.534,1.1)
            panier(o,q-v*.83-u*2.251,.488,g,False)
        elif i%3==1 or j>2 or k==2:
            oeil(o,q-v*.252+Y*1.84,-v,.743,"a8e8d2",False)
            lanterne(o,q-v*.54+Y*1.407-u*1.532,.78)
        else:
            huis(o,q-v*.188,-v,ton)
            lanterne(o,q-v*.51+Y*1.55+u*1.76,.86)
    for j in range(8):
        a=origine+j*tau/8
        q=p+Y*(h-.45)+radial(a)*9.12
        o.poutre(q,q-Y*.84,.034,RIVE,FER)
        lanterne(o,q-Y*1.43,1.02,"ffd788")


def escalier(g,p,direction,k):
    """Cinq tours de 4,20 m. Une issue radiale après le dernier tour."""
    origine=direction+pi*.5
    o=g.lot("EscalierLevant" if k==1 else "EscalierCouchant")
    n=140
    o.fut(p-Y*.22,p+Y*25.18,1.62,1.45,BOIS_OMBRE,TRONC,18)
    g.contact.fut(p-Y*.22,p+Y*25.18,1.569,1.49,"777777",BLOC,24)
    for i in range(18):
        d=radial(i*tau/18+origine)
        o.fut(p+d*1.482,p+d*1.424+Y*25.18,.174,.098,melange(RIVE,.88+.148*cos(i)),BOIS,7)
    for j in range(8):
        disque(o,p+Y*(1.986+j*3.19),Y,1.71,.103,OR,LAITON,32)
    for i in range(n):
        a,b=origine+i*tau/28,origine+(i+1)*tau/28
        u,v=radial(a),radial(b)
        h=i*.15
        pied,haut=p+Y*h,p+Y*(h+.15)
        # Deux triangles coplanaires par moitié de marche, sans hauteur de marche
        # dans le contact. Le nez reste au plus à 7,5 cm du sol du marcheur.
        for demi in range(2):
            d0,d1=radial(a+(b-a)*demi*.5),radial(a+(b-a)*(demi+1)*.5)
            q,t=pied+Y*.075*demi,pied+Y*.075*(demi+1)
            g.contact.face([q+d0*1.47,t+d1*1.47,t+d1*4.09],"777777",BLOC)
            g.contact.face([t+d1*4.09,q+d0*4.09,q+d0*1.47],"777777",BLOC)
        sol=melange(BOIS_MIEL,.85+.154*sin(i))
        bande(o,p,1.52,4.082,h+.075,a,b,sol)
        bande(o,p,1.52,4.082,h-.227,a,b,BOIS_OMBRE)
        paroi(o,p,4.082,a,b,h-.231,h+.075,RIVE)
        o.face([pied+u*1.48-Y*.228,pied+u*1.48+Y*.075,pied+u*4.09+Y*.075,pied+u*4.09-Y*.228],RIVE,BOIS)
        o.poutre(pied+u*1.55+Y*.075,pied+u*4.067+Y*.075,.048,OR,LAITON)
        if i%28 in (0,1,2,25,26,27):
            continue
        a0,a1=pied+u*3.95,haut+v*3.95
        o.fut(a0-Y*.12,a0+Y*1.039,.094,.069,BOIS_OMBRE,BOIS,8)
        o.fut(a0+Y*.633,a0+Y*.807,.113,.087,OR,LAITON,8)
        for y in (.294,1.018):
            o.poutre(a0+Y*y,a1+Y*y,.101 if y<.5 else .179,BOIS_MIEL,BOIS)
        g.contact.face([a0-Y*.123,a1-Y*.123,a1+Y*1.07,a0+Y*1.07],"777777",BLOC)
        if i%7==0: lanterne(o,a0+Y*1.106,.71)
    for j in range(1,6): galerie(g,p,j,origine,k)
    v=acces(k)[0]
    u=Y.cross(v)
    # Un filet clair conduit au jour depuis le dernier palier.
    for r in (-.972,.972):
        o.poutre(p+v*5.243+u*r+Y*21.028,p+v*14.614+u*r+Y*21.028,.051,OR,LAITON)


def hall(g,k,p,a):
    o=g.lot("HalleDuTronc%d"%k)
    # Cernes ovales et trois bandes d'incrustation au pied de la souche.
    disque(o,p-Y*.043,Y,14.48,.106,"b57945",BOIS,64)
    for j in range(24):
        r=1.83+j*.481
        anneau(o,p+Y*.014,X,Z,r,.016+(.013 if j%5==0 else .0),
               melange("754622",g.r.uniform(.81,1.27)),BOIS,60,rayon_v=r*(1.+.008*sin(j)))
    for i in range(10):
        v=radial(a+(i+1)*tau/11)
        b=p+v*12.487
        if i%2==0:
            etal(g,o,b,-v,[VERT,"84382e","ca713c",BLEU,"82963b"][i//2],k+i)
        else:
            huis(o,p+v*13.276,-v,[VERT,"8f4927",BLEU][(i+k)%3])
            appui(g,p+v*13.403+Y*1.532,(5.637,3.21,.38),-v)
    if k in (1,2):
        escalier(g,p,a,k)
        disque(o,p+Y*25.104,Y,14.25,.326,RIVE,BOIS,48)
    else:
        o.fut(p-Y*.34,p+Y*9.41,1.11,.847,BOIS_OMBRE,TRONC,16)
        g.contact.fut(p,p+Y*9.43,1.14,.86,"777777",BLOC,14)
        disque(o,p+Y*9.32,Y,14.417,.42,BOIS_OMBRE,BOIS,48)
        for j in range(9):
            v=radial(a+tau*j/9)
            o.courbe([p+v*.88+Y*3.6,p+v*1.7+Y*6.7,p+v*4.5+Y*8.15,p+v*13.7+Y*9.08],
                     [.28,.38,.42,.3],BOIS_MIEL,BOIS,8)
            o.poutre(p+v*5.77+Y*8.79,p+v*5.77+Y*4.32,.047,OR,LAITON)
            lanterne(o,p+v*5.77+Y*3.43,1.62)
            oeil(o,p+v*13.62+Y*6.04,-v,.94,"ffce86",False)
        for y in (1.42,3.12,4.7):
            anneau(o,p+Y*y,X,Z,1.146,.089,OR,LAITON,32)
        for j in range(6):
            v=radial(tau*j/6)
            o.bloc(p+v*2.1+Y*.29,(1.93,.52,.54),BOIS_MIEL,BOIS,(Y.cross(v),Y,v))
            appui(g,p+v*2.1+Y*.27,(1.93,.54,.54),v)
        bel_etage(g,p)


def couronne(g,p,k,hauteur=47.,echelle=1.,ton="769a36",nom="Cime"):
    """Chaîne des charpentières, feuilles tendres et grappes en suspension."""
    o=g.lot(nom+str(k))
    r=g.r
    debut=p+Y*hauteur
    for i in range(13):
        a=i*2.39+k*1.864
        d=radial(a)
        u=d.cross(Y)
        q=debut+Y*(.93*i)+d*4.82*echelle
        l=(23.42-1.11*i+r.uniform(-1.9,1.9))*echelle
        bout=branche(o,q,a,l,2.382*echelle,RIVE,r,9)
        t=melange(ton,.739+i*.047)
        for j in (-1,1):
            v=radial(a+j*.96)
            b=q.lerp(bout,.67)
            f=branche(o,b,a+j*.96,l*.47,1.03*echelle,"68432d",r,8)
            houppier(o,f,7.728*echelle,5.742*echelle,t,r,1)
            for ii in range(4):
                tige=f+radial(ii*2.39)*echelle*4.5-Y*.225
                houppier(o,tige,4.418*echelle,3.376*echelle,melange(t,r.uniform(.79,1.13)),r,0)
        houppier(o,bout,9.42*echelle,6.53*echelle,melange(t,1.1),r,2)
        for j in (-1,0,1):
            tige=bout+u*5.106*j*echelle
            if (i+j)%3==0:
                tige-=Y*2.66*echelle
                for m in range(9):
                    bas=tige+u*.36*sin(m)-Y*1.04
                    o.poutre(tige,bas,.072,RIVE,TRONC)
                    limbe(o,tige,u*.951*(-1)**m-Y*1.57+d*.396,d*.462,t)
                    tige=bas
                o.boule(tige,(.261,.542,.26),"ffbf6b",LAMPE,6,3)
    houppier(o,debut+Y*19.7,12.97*echelle,7.24*echelle,melange(ton,1.29),g.r,2)


def balcon(o,p,v,col,w=2.334):
    u=Y.cross(v)
    axe=(u,Y,v)
    o.bloc(p+v*.349,(w,.257,1.38),RIVE,BOIS,axe)
    for s in (-1,1):
        a=p+u*s*(w*.5-.24)
        o.poutre(a-v*.316-Y*1.1,a+v*.911-Y*.13,.149,BOIS_MIEL,BOIS)
        o.poutre(a+v*.923,a+v*.923+Y*.856,.101,OR,LAITON)
    for y in (.22,.84):
        o.bloc(p+v*.929+Y*y,(w,.097,.097),col,BOIS,axe)
    for j in range(5):
        a=p+v*.931+u*(j-2)*w*.15
        o.poutre(a+Y*.27,a+Y*.815,.06,OR,LAITON)


def baobab(g,p,k):
    o=g.lot("Ecorce%d"%k)
    ton=["9c6238","905030","865236"][k]
    teinte=[VERT,BLEU,"9a4536"][k]
    a=atan2(PLAZA.z-p.z,PLAZA.x-p.x)
    ext=[(-.54,16.33),(1.2,15.37),(5.24,15.),(11.,14.91),(18.1,14.45),(25.,14.03),
         (31.,13.14),(36.5,12.46),(43.,11.18),(49.,10.79),(55.,11.14),(59.,12.51)]
    n=64
    issues=acces(k)
    for i in range(n):
        b,c=a+tau*i/n,a+tau*(i+1)/n
        v=radial(b)
        w=radial(c)
        u=Y.cross(v)
        r=g.r.uniform(-.061,.221)
        t=melange(ton,g.r.uniform(.774,1.114))
        porte=i in [0,1,n-1,n-2]
        milieu=radial((b+c)*.5)
        passage=any(milieu.dot(d)>cos(.161) for d in issues)
        baie=passage or (k==0 and milieu.z>cos(.701))
        for j,((h0,r0),(h1,r1)) in enumerate(zip(ext,ext[1:])):
            if porte and j<2: continue
            if baie and j==4:
                for bas,haut in ((h0,20.981),(24.53,h1)):
                    ra=r0+(r1-r0)*(bas-h0)/(h1-h0)
                    rb=r0+(r1-r0)*(haut-h0)/(h1-h0)
                    o.face([p+Y*bas+v*ra,p+Y*haut+v*rb,p+Y*haut+w*rb,p+Y*bas+w*ra],t,TRONC)
                continue
            q0,q1=p+Y*h0,p+Y*h1
            o.face([q0+v*r0,q1+v*r1,q1+w*r1,q0+w*r0],melange(t,1.+.093*cos(i+j)),TRONC)
            if (i+j)%4==0 or i%3==0:
                f=v.lerp(w,.25+r)
                o.courbe([q0+v*(r0-.124),q0.lerp(q1,.52)+f*(.5*r0+.5*r1+.081),
                          q1+w*(r1-.093)],[.18,.27,.112],melange(t,.67),TRONC,5)
        if not porte:
            paroi(o,p,13.728,b,c,-.17,13.36,melange("995933",.91+.117*cos(i)))
            paroi(g.contact,p,13.612,b,c,-.46,13.3,"777777",BLOC)
        else:
            bande(o,p,13.71,15.04,5.24,b,c,BOIS_MIEL)
        bas=5.2 if porte else -.46
        if baie:
            paroi(g.contact,p,15.09,b,c,bas,20.961,"777777",BLOC)
            paroi(g.contact,p,15.09,b,c,24.53,55.,"777777",BLOC)
        else:
            paroi(g.contact,p,15.09,b,c,bas,55.,"777777",BLOC)
        if i not in (0,1,2,62,63) and i%3==0:
            amp=g.r.uniform(3.21,6.66)
            pied=p+v*15.09
            torsion=u*g.r.uniform(-.84,.846)
            o.courbe([p+v*13.85+Y*14.12,pied-Y*.49+Y*7.38,pied+torsion+Y*3.39,
                      pied+v*1.48+Y*.93,pied+v*amp-Y*.059+torsion,pied+v*(amp+2.22)-Y*1.14],
                     [.34,.467,.91,1.07,.561,.134],melange(t,.762),TRONC,8,lisser=True)
            ax=pied+v*1.295+Y*.732
            appui(g,ax,(1.59,1.738,3.724),v)
            for j in range(7):
                q=pied+v*g.r.uniform(1.38,4.11)+u*g.r.uniform(-1.66,1.67)
                buisson(o,q,g.r.uniform(.36,1.17),g.r,"6c9543",7,j==2)
            if i%2==0:
                a0=pied+Y*8.46+v*.41
                for m in range(9):
                    a1=a0+u*(.31*sin(m*.812))+v*.046-Y*.486
                    o.poutre(a0,a1,.037,"486532",LIMBE)
                    limbe(o,a0,u*(-1)**m*.547+v*.087-Y*.641,u*.187,"729539" if m%2 else "8ab449")
                    a0=a1
    for s in (-1,1):
        d=radial(a+s*tau*2/n)
        q=p+d*14.594
        o.bloc(q+Y*2.42,(.23,5.72,1.997),BOIS_MIEL,BOIS,(Y.cross(d),Y,d))
        appui(g,q+Y*2.42,(.23,5.72,1.997),d)
    # Les menuiseries suivent le rayon de chaque étage, en quinconce.
    for j,(h,r) in enumerate([(6.43,15.15),(11.35,15.1),(16.4,14.81),
                  (21.22,14.59),(27.2,14.06),(33.72,13.06),(40.33,12.116)]):
        for i in range(12):
            b=a+(i+.466*(j%2))*tau/12
            v=radial(b)
            u=Y.cross(v)
            q=p+Y*h+v*r
            if j==3 and (any(v.dot(d)>cos(.34) for d in issues) or (k==0 and v.z>cos(.766))):
                continue
            if (i+j)%3==1:
                oeil(o,q+Y*1.44,v,.867,"ffe18c" if (i+j)%2 else "8fc6bd",False)
            else:
                o.bloc(q+Y*1.34,(2.403,3.21,.68),RIVE,BOIS,(u,Y,v))
                for s in (-1,1):
                    o.bloc(q+Y*1.5+u*.491*s+v*.393,(.841,2.297,.14),
                           "ffd788" if (i+j+k)%3 else "7ca6a0",LAMPE,(u,Y,v))
                for y in (1.18,2.02,2.76):
                    o.bloc(q+Y*y+v*.466,(2.114,.105,.104),RIVE,BOIS,(u,Y,v))
                balcon(o,q+v*.472,v,teinte,3.183)
                o.bloc(q+Y*3.013+v*.473,(2.94,.294,1.46),teinte,BOIS,(u,Y,v))
        if j in (1,3,5):
            anneau(o,p+Y*(h-(.517 if j==3 else .29)),X,Z,r+.11,.241,BOIS_OMBRE,BOIS,64)
            anneau(o,p+Y*(h-(.383 if j==3 else .064)),X,Z,r+.155,.071,OR,LAITON,64)
    v=radial(a)
    arche(g,o,p+v*15.44,v,4.751,4.886,teinte)
    hall(g,k,p,a)
    for issue in issues: arcade(g,o,p,issue,teinte)
    couronne(g,p,k,[47.,43.,45.][k],1.,["819e3f","588c3b","a2aa38"][k],"CimeZumfut")


def passerelle(g,a,b,k):
    o=g.lot("Passerelle%d"%k)
    v=(b-a).normalized()
    u=Y.cross(v)
    depart=a+v*14.279+Y*21.
    fin=b-v*14.279+Y*21.
    n=64
    def q(t):
        # La pente s'annule à chaque raccord au tronc.
        return depart.lerp(fin,t)-Y*3.34*sin(pi*t)**2
    for j in range(n):
        p,t=q(j/n),q((j+1)/n)
        planches=[p-u*1.461,p+u*1.461,t+u*1.461,t-u*1.461]
        g.contact.face(planches,"777777",BLOC)
        o.face([r+Y*.018 for r in planches],melange(BOIS_MIEL,g.r.uniform(.79,1.07)),BOIS)
        o.face([r-Y*.159 for r in reversed(planches)],RIVE,BOIS)
        for s in (-1,1):
            x,y=p+u*s*1.344,t+u*s*1.344
            g.contact.face([x-Y*.172,y-Y*.172,y+Y*1.31,x+Y*1.31],"777777",BLOC)
            o.poutre(x-Y*.12,y-Y*.12,.304,RIVE,BOIS)
            o.poutre(x+Y*1.3,y+Y*1.3,.155,VERT,BOIS)
            o.poutre(x,y+Y*1.27,.086,OR,LAITON)
            if j%2==0:
                o.poutre(x-Y*.53,x+Y*1.46,.184,RIVE,BOIS)
            if j%12==4:
                o.poutre(x-Y*.61,x,.086,OR,LAITON)
                lanterne(o,x-Y*1.67,1.58,"ffda8b")


def jardin(g,o,p,v,j):
    """Les murets larges portent des bancs devant les parterres."""
    u=Y.cross(v)
    axes=(u,Y,v)
    w=6.7 if j%2==0 else 5.313
    appui(g,p+Y*.336,(w,.661,1.94),v)
    o.bloc(p+Y*.316,(w,.634,1.928),"a1845d",GRÈS,axes)
    o.bloc(p+Y*.619,(w+.117,.155,2.012),"e2c38a",GRÈS,axes)
    o.bloc(p+Y*.716,(w-.18,.116,1.847),"536730",MOUSSE,axes)
    for i in range(-2,3):
        q=p+u*i*w*.164
        o.bloc(q+Y*.374+v*.968,(w*.157,.32,.067),VERT,ÉMAIL,axes)
        o.bloc(q+Y*.374+v*1.01,(.14,.18,.063),OR,LAITON,axes)
        buisson(o,q+Y*.721,g.r.uniform(.62,.95),g.r,"819542",9,i%2==0)
    for k in range(18):
        a=p+Y*.747+u*g.r.uniform(-w*.472,w*.472)+v*g.r.uniform(-.769,.769)
        buisson(o,a,g.r.uniform(.23,.591),g.r,g.r.choice(["6d954b","768f3e","48944c"]),6)
        b=a+Y*g.r.uniform(.245,.657)
        o.poutre(a,b,.014,"5a783b",LIMBE)
        for i in range(6):
            d=radial(i*tau/6.)
            limbe(o,b,d*.167+Y*.109,d.cross(Y)*.064,["e86b56","ffc348","fff1a7","db7791"][j%4],PETALE)
    if j%2==0:
        q=p+v*1.31
        o.bloc(q+Y*.47,(3.3,.14,.71),BOIS_MIEL,BOIS,axes)
        for s in (-1,1):
            o.bloc(q+u*s*1.338+Y*.221,(.166,.484,.52),RIVE,BOIS,axes)
        appui(g,q+Y*.245,(3.29,.53,.681),v)
    else:
        o.fut(p+Y*.733,p+Y*3.86,.158,.102,RIVE,BOIS,9)
        for s in (-1,1):
            o.poutre(p+Y*3.71,p+u*s*1.122+Y*3.71,.105,RIVE,BOIS)
            lanterne(o,p+u*s*.84+Y*2.821,1.33,"fff3bc")


def place_fleurie(g):
    o=g.lot("JardinsPlace")
    # Les axes de la porte, du pont ouest et des trois entrées restent libres.
    for j,(x,z) in enumerate([(760,1830),(804,1833),(768,1859),(797,1864),
                            (752,1811),(812,1813),(728,1828),(842,1839),
                            (761,1892),(799,1892),(770,1928),(793,1928),
                            (771,1899),(792,1908),(758,1770),(814,1762)]):
        p=point(x,12,z)
        v=(PLAZA-p).normalized() if z<1890 else X*(1 if x<780 else -1)
        jardin(g,o,p,v,j)
    # Quatre festons de fanions et d'ambre suspendus entre les racines hautes.
    for k in range(2):
        for s in (-1,1):
            q=point(780+s*12,12,1947-k*50.)
            t=point(780-s*12,12,1947-k*50.)
            o.fut(q+Y*3.26,q+Y*6.37,.144,.086,RIVE,BOIS,7)
            o.fut(q+Y*6.37,q+Y*6.94,.236,.012,OR,LAITON,7)
            if s<0: continue
            for j in range(24):
                def haut(i):
                    return q.lerp(t,i/24.)+Y*(6.22-1.773*sin(pi*i/24))
                a,b=haut(j),haut(j+1)
                o.poutre(a,b,.039,BOIS_OMBRE,TRONC)
                col=[VERT,"e89838","9d363f","ecca61",BLEU][(j+k)%5]
                o.face([a,a.lerp(b,.5)-Y*.743+Z*.16,b],col,ÉTOFFE)
                if j%4==2: lanterne(o,a-Y*.74,1.04)
    for i in range(18):
        a=i*tau/18
        p=PLAZA+radial(a)*g.r.uniform(83.,105.)
        if abs(p.x-780)<32 or abs(p.z-1840)<11: continue
        o.fut(p-Y*.3,p+Y*9.4,.719,.289,RIVE,TRONC,9)
        appui(g,p+Y*4.48,(1.157,9.3,1.157))
        for j in range(6):
            q=branche(o,p+Y*(3.46+j*1.07),j*2.37,5.23,.297,RIVE,g.r)
            houppier(o,q,4.163,3.874,["719a40","a48530","bc783d"][i%3],g.r,1)
    for s in (-1,1):
        for j in range(6):
            q=PLAZA+X*s*(10.3+j*5.31)+Z*6.1
            q.z+=sin(j*.817)*2.1
            if (q-TRONCS[1]).length<23. or (q-TRONCS[2]).length<23.: continue
            o.fut(q,q+Y*.751,.35,.416,"397e74",ÉMAIL,10)
            disque(o,q+Y*.767,Y,.433,.09,OR,LAITON,10)
            buisson(o,q+Y*.787,.926,g.r,"588839",11,True)


def ville(g):
    place_fleurie(g)
    o=g.lot("Place")
    arche(g,o,PLAZA,radial(.913),7.37,6.28,VERT,True)
    arche(g,o,point(780,12,1965),Z,7.272,5.47,VERT)
    arche(g,o,point(780,12,1720),-Z,9.122,6.54,BLEU)
    for i,(motif,x,z,w,t,a) in enumerate(plan.lire(plan.MONDE/"zumfut.json")["batiments"]):
        if abs(x-780)>108 or abs(z-1840)>106: continue
        p=point(x,12,z)
        if motif=="boutique":
            v=(PLAZA-p).normalized() if z<1914 else X
            u=Y.cross(v)
            col=["7f3c33","387e70","ad682a","295469","627139"][i%5]
            etal(g,o,p+v*.948,v,col,i)
            o.bloc(p-v*.796+Y*1.762,(5.5,3.94,1.57),RIVE,BOIS,(u,Y,v))
            appui(g,p-v*.796+Y*1.762,(5.5,3.94,1.57),v)
            enseigne(o,p+v*1.57+u*2.996+Y*2.16,v,col)
            o.poutre(p+u*2.097+v*1.332+Y*2.719,p+u*3.632+v*1.332+Y*2.719,.15,RIVE,BOIS)
        if motif=="arbre":
            o.fut(p-Y*.22,p+Y*6.37,.412,.16,BOIS_OMBRE,TRONC,8)
            appui(g,p+Y*2.91,(.713,6.04,.713))
            for k in range(5):
                d=radial(k*2.39)
                q=branche(o,p+Y*(2.73+k*.649),k*2.39,2.732,.186,RIVE,g.r)
                houppier(o,q,2.533,2.335,"b9bd54" if k%2 else "c5713f",g.r,1)
    for s in [-1,1]:
        for j in range(6):
            p=point(780+s*12,12,1947-j*10.)
            if s<0 and j in [3,4]: continue
            o.fut(p,p+Y*3.39,.178,.128,RIVE,BOIS,8)
            o.poutre(p+Y*3.28,p-X*.94*s+Y*3.28,.116,BOIS_MIEL,BOIS)
            lanterne(o,p-X*.77*s+Y*2.317,1.41)
            appui(g,p+Y*1.65,(.308,3.4,.308))
            for i in range(6):
                buisson(o,p+radial(tau*i/6)*.68,.7,g.r,"64873b",9,i%2==0)
    for k in range(2): passerelle(g,TRONCS[0],TRONCS[k+1],k)


def main():
    mat=preparer()
    h=plan.sol(plan.lire(plan.DOSSIER/"traces.json"))
    g=Decor("Marche",h)
    ville(g)
    lots={"marche":g.finir(mat)}
    for k,p in enumerate(TRONCS):
        nom=("septentrion","atelier","echoppes")[k]
        g=Decor(nom.capitalize(),h)
        baobab(g,p,k)
        lots[nom]=g.finir(mat)
    livrer("Zumfut","zumfut",lots,(780,-1840,29),113.,("Contacts",))


if __name__=="__main__":
    main()
