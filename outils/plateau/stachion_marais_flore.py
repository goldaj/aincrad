"""Roselière, berge et eau libre. Banque additive réutilisable, en mètres."""
import json
from math import cos,sin,tau,ceil,hypot
from random import Random

from fabrique_blender import (
    point as p,X,Y,Z,radial,feuille,melange,corolle,TRONC,
    MOUSSE,FRUIT,LIMBE,PETALE,
)
from rovia_canopee import feuillage
from karluin_verger import brassee
from stachion_sylve import tronc

BANQUE="roseliere"
MENTHE=("507b51","7e9c56","86944a","617d37","9aad65")
PRAIRIE=("95a148","5c8c42","709556","c8ae59","729452")
CANNE=("e3cb87","a7af5f","bc9448","86a14b","788c43")


def saule(lots,r,k):
    o,c,f,b,t,d=lots
    h=(8.671,12.284,10.775)[k]
    ep=(.452,.571,.493)[k]
    r0=(3.215,4.543,4.119)[k]
    ton=("876751","655047","747163")[k]
    teintes=(MENTHE,("7e9637","aebc4d","829947","aec660"),("537b69","4e8d70","668958","72aa76"))[k]
    s=radial(k*2.452)
    ps=[Y*j+s*(a*ep) for j,a in (
        (-1.077,0.),(.094,.0),(.476,.063),(1.57,.412),(.323*h,1.091),
        (.487*h,.279),(.651*h,.78),(.841*h,1.479))]
    rs=[ep*i for i in (1.372,1.387,1.144,1.046,.822,.554,.408,.172)]
    tronc(o,c,d,ps,rs,ton,k+6,r)
    for j in range(12):
        u=radial(j*2.3999+k*.792)
        v=u.cross(Y)
        i=j/12.
        l=r0*(.987-.684*i*i)*r.uniform(.784,1.031)
        q=Y*(h*(.506+.416*i)+r.uniform(-.347,.276))+u*l+s*.313
        a=ps[3+j//4].lerp(ps[4+j//4],.116+.214*(j%4))
        m=a.lerp(q,.44)+v*.282+Y*.768
        n=a.lerp(q,.728)+Y*.506-v*.177
        charpente=o if j<4 else b
        charpente.courbe([a,m,n,q],[ep*.542,ep*.414,.098,.041],ton,TRONC,4)
        teinte=melange(r.choice(teintes),.767+i*.476)
        for t0 in (-1,1):
            w=(u+v*.636*t0).normalized()
            a0=q+v*t0*.497-u*.381
            feuillage(f,a0,(w+Y*.428).normalized(),w.cross(Y),Y,r0*.37,teinte,2,.157)
            feuillage(f,a0+Y*.551,(w+Y*.227).normalized(),w.cross(Y),-Y,
                      r0*.426,teinte,3,.091)
            brassee(t,a0+Y*.268,r0*.269,teintes,r,h=.59,nb=6)
        for i0 in range(6):
            debut=q+u*r.uniform(-.284,.287)+v*r.uniform(-.988,.988)
            longueur=min(debut.y-.636,r.uniform(h*.23,h*.423))
            milieu=debut-Y*(longueur*.415)+u*.236
            fin=debut-Y*longueur+u*r.uniform(-.157,.634)+v*r.uniform(-.281,.281)
            b.fut(q,debut,.038,.019,ton,TRONC,4,cap=False)
            b.courbe([debut,milieu,fin],[.019,.016,.009],teinte,TRONC,4,cap=False)
            for x in range(12):
                z=(x+.561)/12
                ancre=debut.lerp(milieu,z/.415) if z<.415 else milieu.lerp(fin,(z-.415)/.585)
                w=radial(x*2.414+j*.997)
                # Feuilles isolées sur la dernière retombée, sous les masses lointaines.
                feuille(d,ancre,w*.136-Y*r.uniform(.213,.327),w.cross(Y)*.05,
                        r.choice(teintes),vent=13.)
    for j in range(5):
        u=radial(j*tau/5)
        v=u.cross(Y)
        a=u*ep*.376+Y*r.uniform(.336,.769)
        b0=u*r.uniform(1.05,1.552)+v*.141+Y*.246
        b.courbe([a,b0,b0+u*.631-Y*.69],[.226,.159,.079],ton,TRONC,5)
        d.boule(b0,(.331,.154,.272),"758639",MOUSSE,6,3)


def souche(lots,r,k):
    o,c,d=lots
    ton=("71533d","867464")[k]
    h=(1.87,2.426)[k]
    ax=radial(k*1.711)
    ps=[-Y*.574,Y*.32+ax*.137,Y*h*.77+ax*.32,Y*h+ax*.274]
    for lot in (c,o):lot.courbe(ps,[.563,.487,.319,.254],ton,TRONC,7)
    for i in range(7):
        u=radial(i*2.39+k)
        v=u.cross(Y)
        t=ps[-1]+u*.177
        o.fut(t-Y*.166,t+Y*r.uniform(.144,.516),.102,.031,"c4935b",TRONC,4)
        q=ps[1]+u*r.uniform(.814,1.327)
        o.courbe([ps[1],q+v*.164-Y*.058,q+u*.386-Y*.876],[.276,.116,.067],ton,TRONC,5)
        m=ps[1].lerp(ps[2],.118+.127*i)+u*.334
        d.boule(m,(.238,.066,.188),"b06a35",FRUIT,8,4)
        d.boule(m-Y*.038,(.211,.046,.16),"dcb374",FRUIT,7,3)
        feuille(d,q,u*.158+Y*.319,v*.121,r.choice(MENTHE))
    o.boule(Y*.331+ax*.32,(.411,.228,.493),"7a8943",MOUSSE,7,3)
    a=ps[2]
    b0=a+ax*1.092+Y*.762
    o.courbe([a,a+ax*.731+Y*.152,b0],[.202,.157,.068],ton,TRONC,5)


def roseliere(lots,r,k):
    o,d=lots
    h=(1.887,2.411,1.446)[k]
    for j in range(14):
        u=radial(j*2.39)
        a=u*r.uniform(.039,.656)-Y*.182
        v=radial(j*.76+1.215)
        w=v.cross(Y)
        t=a+v*r.uniform(.107,.374)+Y*h*r.uniform(.628,1.112)
        teinte=r.choice(CANNE)
        base=w*.036
        m=a.lerp(t,.539)+Y*.163
        o.face([a-base,a+base,m+w*.047,m-w*.042],teinte,LIMBE,vent=14.)
        o.face([m-w*.042,m+w*.047,t],teinte,LIMBE,vent=14.)
        if j%3==0:
            b=t+Y*.099
            d.fut(a,b,.013,.008,teinte,TRONC,4,cap=False)
            ton=("8f5c3d","c29157","825137")[k]
            d.courbe([b,b+Y*.056,b+Y*.289,b+Y*.33],[.016,.043,.039,.014],ton,FRUIT,6)
            d.fut(b+Y*.317,b+Y*.465,.009,.002,"e2c788",FRUIT,4)
        for s in (-1,1):
            feuille(d,a+Y*.224,w*(s*.274)+v*.369+Y*h*r.uniform(.361,.716),
                    v*.052,r.choice(MENTHE))


def iris(lots,r,k):
    o,d=lots
    teinte=("995a9c","f4bf38","718ac8")[k]
    for j in range(8):
        u=radial(j*2.397)
        q=u*r.uniform(.024,.319)-Y*.13
        for s in (-1,1):
            t=radial(k*3.41+j)*s
            feuille(o,q,t*r.uniform(.216,.394)+Y*r.uniform(.484,.869),
                    t.cross(Y)*.05,r.choice(MENTHE))
        if j%3:continue
        a=q+Y*r.uniform(.895,1.157)+u*.159
        o.fut(q,a,.017,.009,"638e41",TRONC,4,cap=False)
        corolle(o,a,X,Z,.149,teinte,nb=3,bouton="ffe88b")
        for i in range(3):
            t=radial(i*tau/3+.727)
            b=t.cross(Y)
            feuille(d,a,t*.126+Y*.151,b*.068,melange(teinte,1.25),vent=14.,mat=PETALE)
            feuille(d,a+t*.029,t*.157-Y*.069,b*.072,teinte,vent=14.,mat=PETALE)
            d.fut(a+Y*.027,a+Y*.108+t*.034,.014,.006,"e6a739",FRUIT,5)


def laiche(lots,r,k):
    o,d=lots
    for j in range(24):
        u=radial(j*2.396)
        a=u*r.uniform(.01,.451)-Y*.142
        t=a+u*r.uniform(.13,.537)+Y*r.uniform(.38,.893)
        v=u.cross(Y)
        ton=r.choice(PRAIRIE if k else MENTHE)
        m=a.lerp(t,.551)+Y*.124
        o.face([a-v*.041,a+v*.032,m+v*.052,m-v*.043],ton,LIMBE,vent=14.)
        o.face([m-v*.043,m+v*.052,t],melange(ton,1.16),LIMBE,vent=14.)
        if j%3==0:
            b=t+Y*.167
            d.fut(m,b,.008,.004,ton,TRONC,4,cap=False)
            for s in (-1,1):
                d.fut(b-Y*.128,b+v*.033*s+Y*.079,.023,.005,"c89b56",FRUIT,4)
        else:
            feuille(d,a,u*.415+v*.117+Y*r.uniform(.31,.651),v*.039,ton)


def lotus(lots,r,k):
    o,d=lots
    for j in range(5):
        u=radial(j*2.391+.384*k)
        q=u*(.436+.094*j if j else 0.)+Y*(.013+.007*j)
        l=r.uniform(.222,.386)
        teinte=r.choice(("47875c","4b7756","7a9a60","76914a"))
        def bord(i):
            v=radial(i*tau/12+j*.386)
            return q+v*l*(1.+.037*cos(i*8.331))+Y*(.016+.011*cos(2.28*i))
        for i in range(11):
            a,b=bord(i),bord(i+1)
            o.face([q,a,b],melange(teinte,.938+.051*sin(i)),LIMBE)
            if i%2==0:
                d.face([q+Y*.004,q.lerp(a,.682)+Y*.005,q.lerp(a.lerp(b,.121),.676)+Y*.005],
                       "88ac69",LIMBE)
        if j==0 or (j==3 and k==0):
            q0=q+Y*.118
            d.fut(q-Y*.107,q0,.018,.014,"548259",TRONC,5)
            corolle(d,q0,X,Z,.156,("f9dcda","fff4bf")[k],nb=9,relief=True)
            for i in range(7):
                t=radial(i*tau/7)
                feuille(d,q0,t*.117+Y*.127,t.cross(Y)*.055,"ffeabf",vent=0.,mat=PETALE)


def fabriquer(g,dossier=None):
    """La banque, les portées et les gabarits de tous ses sujets sont indissociables."""
    sujets={}
    familles=(
        ("Saule",3,saule,("",None,"Canop","Tresses","CanopRejets","Pointes"),(0,0,218,122,53)),
        ("Flot",2,souche,("",None,"Polypores"),(162,64)),
        ("Roseau",3,roseliere,("","Fuseaux"),(179,62)),
        ("Iris",3,iris,("","Etamines"),(89,52)),
        ("Laiche",2,laiche,("","Epis"),(84,42)),
        ("Lotus",2,lotus,("","Boutons"),(112,62)),
    )
    for i,(famille,n,recette,prefixes,portees) in enumerate(familles):
        for k in range(n):
            nom=famille+str(k)
            noms=[("Appuis" if a is None else a)+nom for a in prefixes]
            lots=[g.lot(BANQUE,v,"Contacts" if v.startswith("Appuis") else "Roselière",True) for v in noms]
            recette(lots,Random(672011+i*211+k*317),k)
            sommets=[a for obj in lots for a in obj.sommets]
            def rayon(pts):
                return ceil(100.*max(hypot(a,b) for a,b,y in pts))*.01
            fiche=dict(modeles=[v for v in noms if not v.startswith("Appuis")],portees=list(portees),
                       rayon=round(rayon(sommets),2),h=round(max(p0[2] for p0 in sommets),3))
            if None in prefixes:
                c=lots[prefixes.index(None)]
                fiche.update(contact="Appuis"+nom,r_appui_bas=round(rayon(c.sommets),2))
            sujets[nom]=fiche
            for obj in lots:
                obj.centre=p((k-1)*15,0.,i*10.)
            g.ajouter(BANQUE,*lots)
    if dossier:
        dossier.mkdir(parents=True,exist_ok=True)
        fichier=dossier/"stachion_marais.json"
        fichier.write_text(json.dumps(dict(banque=BANQUE,sujets=sujets),ensure_ascii=False,
                                      separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
    return sujets
