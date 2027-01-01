"""Frondaisons en parasol et bouquets de chaleur. Portées additives sur les mêmes pieds."""
from random import Random

from fabrique_blender import (
    BOIS, FRUIT, PLEIN, TRONC, Y, corolle, feuille, melange, point, radial)
from karluin_verger import brassee,racines
from rovia_canopee import feuillage
from stachion_sylve import toupet


BANQUE="ombre_lexio"
FIN="fleurs_lexio"
ZERO=point(0.,0.,0.)
ARBRES=(
    ("OmbrelleCorail",8.84,5.04,"84462e",("639744","96b63c","bad04d","558436"),("fe6830","e64524")),
    ("MurierDesMarches",10.80,4.52,"816143",("388453","52933e","699d38","93be59"),("f7da8d","fffbe1")),
    ("TigeMandarine",5.21,2.52,"855239",("3c813a","6eaa27","849f31","965b37"),("f9a527","fe711e")))
BORD=("NardDesDalles","IrisDuBord","EpiDuSoleil","BuissonDesMarches")
PALETTE=("698446","87aa31","789742","51712f","a4c852")


def lots(g,nom):
    return (g.lot(BANQUE,nom,modele=True),g.lot(FIN,nom+"Fin",modele=True),g.contact(BANQUE,nom))


def poser(g,nom,p,angle,e=1.,distance=0,proche=86):
    g.pose(BANQUE,nom,p,angle,e,distance)
    g.pose(FIN,nom+"Fin",p,angle,e,proche)


def arbre(g,k):
    nom,h,l,écorce,feuilles,pétales=ARBRES[k]
    r=Random(7089021+57*k)
    o,d,c=lots(g,nom)
    f=g.lot(BANQUE,"Canop"+nom,modele=True)
    t=g.lot(FIN,"Canop"+nom+"Fin",modele=True)
    s=h/8.84
    u=radial(k*2.091+.321)
    v=u.cross(Y)
    ps=[s*q for q in (-Y*1.6,Y*.165,Y*1.351-u*.149,Y*2.574-u*.046+v*.241,
                      Y*3.687+u*.36+v*.081,Y*4.29+u*.651+v*.121,Y*5.782+u*.263-v*.1)]
    rs=[s*z for z in (.449,.388,.303,.264,.245,.201,.068)]
    c.courbe(ps[:-1],rs[:-1],écorce,PLEIN,7)
    o.courbe(ps,rs,écorce,TRONC,9,lisser=True)
    racines(d,d,ZERO,s,k,r)
    for i in range(7):
        a=radial(i*2.4)
        d.courbe([p+a*ep*.928 for p,ep in zip(ps[1:5],rs[1:5])],[.051,.032,.024,.012],
                 melange(écorce,r.uniform(1.09,1.35)),TRONC,5)
    for i in range(11):
        u=radial(k+i*2.399+r.uniform(-.23,.23))
        v=u.cross(Y)
        rayon=l*(1.-i*.061)*r.uniform(.802,1.108)
        départ=ps[3+i//4]
        sommet=Y*(h*(.604+i*.032+r.uniform(-.041,.051)))+u*rayon
        a=départ.lerp(sommet,.32)+s*(v*.305+Y*.336)
        b=départ.lerp(sommet,.647)-s*(v*.219+Y*.247)
        o.courbe([départ,a,b,sommet],[x*s for x in (.141,.112,.069,.023)],écorce,TRONC,6)
        for signe in (-1,1):
            axe=(u+v*signe*.944).normalized()
            plein=(Y+axe*.561).normalized()
            fin=sommet+v*signe*s*r.uniform(.641,1.24)-u*r.uniform(.291,.722)+Y*s*r.uniform(-.481,.224)
            d.courbe([a,b.lerp(fin,.485)-Y*.145,fin],[.086*s,.047*s,.012*s],écorce,TRONC,5)
            taille=s*r.uniform(1.109,1.8)
            ton=melange(r.choice(feuilles),.813+i*.039)
            feuillage(f,fin.lerp(sommet,.28),plein,axe.cross(Y),(axe+Y*.477).normalized(),taille,ton,2,.25)
            feuillage(f,fin.lerp(b,.138),(axe+Y*.535).normalized(),axe.cross(Y),
                      (Y-axe*.655).normalized(),taille*.836,r.choice(feuilles),0,.211)
            brassee(t,fin,taille*.678,feuilles,r,h=.451,nb=6)
            for j in range(2):
                q=fin.lerp(sommet,j*.76)
                toupet(d,q,axe,r,feuilles,False)
            a1=fin+axe*.136*s
            if k==2:
                for j in range(3):
                    q=a1+radial(j*2.399)*.082-Y*(.143+.037*j)
                    d.fut(fin,q,.009,.006,écorce,BOIS,4,cap=False)
                    d.boule(q,(.074,.067,.074),r.choice(pétales),FRUIT,6,3)
            else:
                brassee(t,a1,taille*.417,pétales,r,h=.427,nb=3)
                for j in range(2):
                    q=a1+radial(j*2.399)*.118*s-Y*.083*j
                    d.fut(fin,q,.01,.006,écorce,BOIS,4,cap=False)
                    corolle(d,q,v,(u+Y*.413).normalized(),.127*s,r.choice(pétales),nb=5)
        if i%2==0:
            q=b+u*.344*s-v*.631*s
            d.fut(b,q,.051*s,.022*s,écorce,TRONC,5)
            toupet(d,q,-v,r,feuilles,False)
            brassee(t,q,1.147*s,feuilles,r,nb=6)
        brassee(f,sommet,s*r.uniform(1.059,1.539),pétales if k==0 and i%3==0 else feuilles,r,h=.617,nb=7)
    g.ajouter(BANQUE,o,c,f)
    g.ajouter(FIN,d,t)


def planter(g,k,p,angle,e):
    nom=ARBRES[k][0]
    poser(g,nom,p,angle,e,proche=89)
    g.pose(BANQUE,"Canop"+nom,p,angle,e)
    g.pose(FIN,"Canop"+nom+"Fin",p,angle,e,144)


def bouquet(g,k):
    r=Random(747879+k*1013)
    nom=BORD[k]
    o,d,c=lots(g,nom)
    for i in range((18,14,22,18)[k]):
        u=radial(i*2.399+r.uniform(-.315,.315))
        v=u.cross(Y)
        f=r.uniform(.65,1.202)
        l=(.49,.33,.41,.78)[k]*f
        t=r.uniform(.309,.906)
        a=u*l*t*.347-Y*.088
        b=u*l*t+Y*l*(1.331-t)
        axe=b-a
        if k==3:
            m=a.lerp(b,.379)-u*.073+v*.102
            o.courbe([a,m,b],[.018,.012,.007],"6d5434",BOIS,4,cap=False)
            for j in range(6):
                p=m.lerp(b,j*.198)
                feuille(o,p,(v*(-1)**j+Y*.601+u*.573)*.198,u*.089,r.choice(PALETTE))
            if i%2:continue
            for j in range(4):
                q=b+radial(j*1.67)*.091+Y*.056
                d.fut(b,q,.008,.004,"627736",BOIS,4,cap=False)
                corolle(d,q,v,(u+Y*.307).normalized(),.069,r.choice(("df5527","f39637","ffcb67")),nb=5)
        else:
            feuille(o,a,axe,v*(.073 if k!=2 else .025),r.choice(PALETTE))
            if i%4:continue
            t=a+axe*.512+Y*l*.978
            d.fut(a,t,.008,.004,"87a343",BOIS,4,cap=False)
            if k==2:
                d.fut(t-Y*.158,t+Y*.038,.021,.011,"e7ba6d",FRUIT,5)
                for j in range(5):
                    w=radial(j*2.398)
                    q=t-Y*.034*j
                    d.face([q+w*.018,q-w*.018,q+Y*.112+w*.048],"f4d284",FRUIT)
            else:
                corolle(d,t,v,(u+Y*.477).normalized(),l*.219,
                        r.choice((("fcb542","ffee9a"),("7d69c5","e2b9f4"))[k]),nb=(7,5)[k],relief=True)
    g.ajouter(BANQUE,o)
    g.ajouter(FIN,d)


def fleurir(g,k,p,angle,e):
    poser(g,BORD[k],p,angle,e,118 if k==3 else 73,69)


def composer(g):
    for k in range(len(ARBRES)):arbre(g,k)
    for k in range(len(BORD)):bouquet(g,k)
