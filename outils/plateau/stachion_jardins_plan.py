"""Petites plantations hors des axes du 006, sans dépendance de rendu.

On occupe d'abord les coins utiles au cadrage, puis les angles des îlots
en recul. La réserve rectangulaire est commune avec les abords de Stachion.
"""
from math import cos, sin, radians
from random import Random
import csv
import json

from stachion_abords_plan import Reserve, emprise

SOL=2.2
TERRASSE=4.42
ROUE=(747.87,-2737.49)
NORIA=(743.84,-2748.93,755.78,-2727.49)
BANQUE="suribus_jardins"
FIN="suribus_faiences"
PAVILLON="suribus_godets"
TAILLES={"Bosquet":(7.734,6.902),"Figuier":(5.087,4.637),
         "Laurier":(4.23,1.637),"Iris":(3.177,1.156),"Treille":(6.11,3.346),
         "Massif":(4.479,2.911),"Espalier":(1.141,.895)}
VARIANTES={"Bosquet":2,"Figuier":3,"Laurier":3,"Iris":3,"Treille":2,"Massif":3,"Espalier":2}
POINTS=((735.,-2720.),(689.,-2732.),(791.65,-2879.58))
VUES=[(POINTS[0],(709.,-2754.),2.15), (POINTS[1],(708.,-2760.),2.23),
      (POINTS[0],(749.,-2700.),1.284), (POINTS[0],ROUE,1.311),
      (POINTS[1],(680.24,-2721.73),1.187),
      (POINTS[2],(797.91,-2879.58),1.469)]
MARCHE=[POINTS[0],(742.,-2721.),(751.3,-2725.),(754.,-2728.42)]
DETOUR=[(742.,-2721.),(742.92,-2733.),(742.92,-2743.9),(737.,-2752.03),(730.,-2756.)]
PASSAGES=[("flânerie",MARCHE,.912),("noria",DETOUR,.873),
          ("restaurant",[(689.,-2732.),(684.,-2739.4),(675.,-2739.4)],1.303),
          ("pont habité",[(726.06,-2760.),(725.,-2778.),(720.,-2778.)],1.47),
          ("balcons",[(784.,-2880.),(793.,-2880.)],1.63)]


def axes(tr):
    return [(f"{cle}{i}",tr[cle][i]["trace"],tr[cle][i]["largeur"]*.5)
            for cle,idx in (("rues",range(28,56)),("voies",(0,10)),("ponts",(0,))) for i in idx]


def boite(x,z,l,e,a):
    c,s=abs(cos(a)),abs(sin(a))
    return emprise(x,z,l*c+e*s,e*c+l*s)


def reserver(source):
    rep=source/"docs/cartes/006-v1/donnees"
    tr=json.loads((rep/"traces.json").read_text(encoding="utf-8-sig"))
    res=Reserve((543.,-2915.,918.,-2544.))
    for nom,t,r in axes(tr)+PASSAGES:
        res.voie(t,2*r,.344 if nom not in ("rues32","rues43") else .215)
    for a,b,r in VUES:
        res.voie([a,b],2*r,.141)
    res.voie(tr["rivieres"][0][1],30.56)
    res.occupe.extend((NORIA,emprise(805.,-2880.,32.,23.),
                       emprise(760.,-2755.,11.91,11.91),emprise(749.,-2700.,11.987,11.981),
                       emprise(735.,-2720.,7.933,6.717),emprise(721.,-2769.,6.991,20.991)))
    parcelles=[]
    with (rep/"implantations.csv").open(encoding="utf-8-sig",newline="") as f:
        for i,q in enumerate(csv.DictReader(f,strict=True)):
            x,z=float(q["x_est_m"]),float(q["y_sud_m"])
            if (x-735.)**2+(z+2720.)**2>216**2 or q["type"] not in ("arbre","toit"):
                continue
            l,e,a=float(q["largeur_m"]),float(q["profondeur_m"]),radians(float(q["angle_horaire_deg"]))
            b=boite(x,z,l+.886,e+.853,a)
            res.occupe.append(b)
            if q["type"]=="toit":
                parcelles.append((i,x,z,b))
                res.occupe.append(emprise(x,z,(b[2]-x)*2.+4.291,(b[3]-z)*1.313))
    return res,parcelles


def implantation(source):
    res,parcelles=reserver(source)

    def placer(x,z,a,familles,marge=.441,retraits=(0.,),reculs=(0.,)):
        return res.proposer(x,z,a,[(k,TAILLES[k]) for k in familles.split()],marge,retraits,reculs)

    # Aux deux foyers de perspective, les coins carrés de la réserve
    # mordent sur le biais. Ces poses sont revérifiées sur les vrais contours.
    for k,x,z,a in (("Espalier",730.174,-2721.453,1),("Espalier",730.567,-2733.12,3),
                    ("Laurier",746.59,-2709.78,0),("Espalier",756.11,-2708.34,1)):
        res.occupe.append(emprise(x,z,*TAILLES[k],a))
        res.places.append((k,x,z,a))
    # La rue du pont est laissée libre des deux côtés de son axe.
    repere=[(731.271,-2709.,3,"Massif Laurier Iris"),(730.977,-2735.382,3,"Laurier Iris"),
            (732.11,-2744.,3,"Massif Laurier Iris"),(733.65,-2754.,3,"Figuier Massif"),
            (743.144,-2768.7,1,"Massif Laurier"),(748.08,-2783.,1,"Massif Laurier"),
            (734.582,-2697.187,2,"Bosquet Figuier"),(757.978,-2697.224,1,"Treille Massif"),
            (766.6,-2701.177,0,"Figuier Massif"),(761.4,-2718.891,2,"Treille Laurier"),
            (765.91,-2729.719,2,"Massif Laurier"),(751.287,-2721.519,0,"Laurier Iris"),
            (739.72,-2705.61,1,"Massif Laurier"),(738.853,-2731.24,3,"Iris"),
            (751.03,-2754.441,1,"Treille Laurier"),(751.928,-2767.69,2,"Figuier Massif"),
            (734.019,-2770.755,0,"Bosquet Figuier"),(747.86,-2801.54,1,"Treille Figuier"),
            (684.004,-2724.222,1,"Iris"),(683.791,-2716.62,1,"Laurier Iris"),
            (681.12,-2712.515,1,"Figuier Massif"),(679.665,-2730.689,0,"Massif Laurier"),
            (683.288,-2746.29,1,"Laurier Iris"),(683.,-2766.791,1,"Massif Iris"),
            (676.139,-2768.277,1,"Bosquet Figuier"),(682.9,-2696.61,1,"Laurier Iris"),
            (682.776,-2681.1,1,"Massif Laurier"),(684.124,-2659.114,1,"Laurier Iris"),
            (681.66,-2787.12,1,"Massif Laurier"),(670.481,-2750.217,2,"Treille Massif"),
            (765.391,-2773.87,2,"Treille Figuier"),(741.898,-2674.972,2,"Bosquet Figuier")]
    for x,z,a,t in repere:
        placer(x,z,a,t,.183,(0.,1.147,-1.147,2.319,-2.319),(0.,.37,-.37,.79,-.79))
    r=Random(60146)
    # Les plus grandes lacunes entre marché et îlots deviennent des vergers.
    for z in range(-2897,-2554,13):
        for x in range(563,911,15):
            if (x-735.)**2+(z+2720.)**2>181**2 or r.random()<.621:
                continue
            k=r.randrange(4)
            placer(x+r.uniform(-4.,4.),z+r.uniform(-3.,3.),k,
                   r.choice(("Bosquet Figuier","Treille Massif","Figuier Laurier")),2.39)
    # Décrochements de façade. Laisser un accès sur la face du logis.
    r.shuffle(parcelles)
    for i,x,z,b in parcelles:
        if i==393 or r.random()<.477:
            continue
        a=r.choice((1,3))
        m=1 if a==1 else -1
        h=(b[3]-b[1])*.5
        for sign in (-1,1):
            t=z+sign*(h+1.452)
            f=r.choice(("Massif Laurier Iris","Treille Iris","Laurier","Figuier Iris"))
            if placer(x+m*(x-b[0]-.973),t,2 if sign<0 else 0,f,.528,(0.,1.998,-2.039),(0.,sign*.347)):
                break
    return res.places
