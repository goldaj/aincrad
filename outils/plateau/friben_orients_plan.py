"""Lieux des deux rives de la couronne extérieure du 008. Repère X est, Z sud."""
from math import hypot, sin, cos, radians
from pathlib import Path
import json
import csv
from collections import Counter
from lexio_ville_plan import Parcelle
from relief_jeu import Relief

NOM="OrientsFriben"
CENTRE_TRONC=(3690.,1230.)
ENTREE=14.05
ALVEOLE=32.45
PLANCHES=(3910.,-260.)
CHENES=(-2700.,-2930.)
SITES={24:CENTRE_TRONC,25:PLANCHES,26:CHENES}
RAYONS={24:102.,25:102.,26:134.}
BANQUE="orients_lisieres"
FINS="orients_lisieres_fines"
AXE=3895.
RUE=10.851
LARGEUR=2.949


def lire(racine,monde):
    base=racine/"docs/cartes/008-v1/donnees"
    carte=json.loads((base/"traces.json").read_text(encoding="utf-8-sig"))
    empreintes={i:[] for i in SITES}
    with (base/"implantations.csv").open(newline="",encoding="utf-8-sig") as f:
        for ligne in csv.DictReader(f,strict=True):
            x,z,w,d,a=(float(ligne[k]) for k in ("x_est_m","y_sud_m","largeur_m","profondeur_m","angle_horaire_deg"))
            for i,(u,v) in SITES.items():
                if hypot(x-u,z-v)<RAYONS[i]:
                    empreintes[i].append(Parcelle(ligne["type"],x,z,w,d,radians(a)))
    if Counter(t.sorte for e in empreintes.values() for t in e)!=dict(toit=27,kiosque=3,arbre=2,puits=1,tronc=1):
        raise ValueError("Revoir les implantations de l’anneau")
    p=Path(monde)
    doc=json.loads((p/"friben.json").read_text(encoding="utf-8-sig"))
    for i,(x,z) in SITES.items():
        if doc["stations"][i][1:3]!=[x,z]:raise ValueError((i,x,z))
    for k in (9,10):
        if doc["voies"][k]!=carte["voies"][k]["trace"]:raise ValueError(k)
    for k in range(15,20):
        if doc["annexes"][k]!=carte["rues"][k]["trace"]:raise ValueError(k)
    return carte,empreintes,Relief.depuis_disque(p/"friben.bin",doc)


def voies(carte,i):
    x,z=SITES[i]
    for k in ([9,15,16,17,18,19] if i==26 else [10]):
        v=carte["rues" if k>=15 else "voies"][k]
        axe=[p for p in v["trace"] if hypot(p[0]-x,p[1]-z)<RAYONS[i]+15.]
        yield k,axe,v["largeur"]


def rayon(r,a,h):
    return CENTRE_TRONC[0]+r*cos(radians(a)),h,CENTRE_TRONC[1]+r*sin(radians(a))


def volée():
    return [rayon(RUE,24.+k*2.5,ENTREE+(ALVEOLE-ENTREE)*k/120.) for k in range(121)]


def paliers():
    return [rayon(RUE,324.+k*3.,ALVEOLE) for k in range(13)]


def rues_tronc(sol):
    return {"seuil":[(3712.,sol.hauteur(3712.,1230.)+.029,1230.),rayon(15.,0.,ENTREE),
                     rayon(0.,0.,ENTREE),rayon(RUE,15.,ENTREE),volée()[0]],
            "chambre":[paliers()[-1],rayon(5.,0.,ALVEOLE),rayon(0.,0.,ALVEOLE),rayon(3.,180.,ALVEOLE)],
            "loge":[paliers()[-1],rayon(18.931,0.,ALVEOLE)]}


def suspendus(sol):
    ligne=[(AXE,sol.hauteur(AXE,-175.)+.024,-175.),(AXE,19.584,-202.),
           (AXE,20.72,-227.),(AXE,20.01,-255.6),(AXE,20.01,-264.4),
           (AXE,20.443,-292.),(AXE,18.915,-319.),(AXE,sol.hauteur(AXE,-345.)+.024,-345.)]
    for j,(a,b) in enumerate(zip(ligne,ligne[1:])):
        yield j,a,b,(0.,.933,1.187,0.,1.211,.791,0.)[j]


def ligne_pont(sol):
    points=[]
    for _,a,b,f in suspendus(sol):
        n=8 if f else 1
        for k in range(n):
            t=k/n
            points.append((AXE,a[1]+(b[1]-a[1])*t-4*t*(1.-t)*f,a[2]+(b[2]-a[2])*t))
    return points+[b]


def chalet(t):
    return t.sorte=="toit" and abs(t.x+2728.6)<.01


def emprise(sol,t):
    """Le plancher passe au-dessus du plus haut appui du quadrillage local."""
    return .124+max(sol.hauteur(*t.decalage(u*t.largeur,v*t.epaisseur))
                   for u in (-.48,0.,.48) for v in (-.48,0.,.48))


def perron(sol,t):
    h=emprise(sol,t)
    l=min(3.627,max(2.136,(h-sol.hauteur(*t.decalage(0.,t.epaisseur*.73)))*3.518))
    x,z=t.decalage(0.,l+t.epaisseur*.439)
    a,b=t.decalage(0.,t.epaisseur*.439)
    return [(x,sol.hauteur(x,z)+.024,z),(a,h,b),(t.x,h,t.z)]


def liaison(i):
    if i==24:return [(3716.,1230.),(3712.11,1230.)]
    if i==25:return [(3912.21,-173.582),(3895.,-173.582),(3895.,-174.911)]
    if i==26:return [(-2700.,-2930.),(-2714.,-2930.),(-2717.,-2932.),(-2720.,-2939.)]
    raise ValueError(i)
