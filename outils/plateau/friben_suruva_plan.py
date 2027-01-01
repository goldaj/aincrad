"""Suruva, carte et repère métrique. Ce module sert également aux contrôles sans Blender."""
import csv
import json
from collections import Counter
from math import hypot, radians, atan2, pi, cos, sin, tau
from random import Random
from lexio_ville_plan import Parcelle
from stachion_relais_plan import Recul, jalons

NOM="SuruvaFriben"
CENTRE=(0.,1700.)
SOL=10.
RAYON=452.
BEFFROI=(-24.,1714.)
HALLE=(26.,1714.)
PARVIS=10.053
HAUTEUR=3.8
NIVEAUX=5
PORCHES=(0,3,7,10,14,15)
N_MAISONS=18
FACADES="suruva_bourg"
OMBRES="suruva_allees"
FINS="suruva_ouvres"


def lire(racine):
    lieu=racine/"docs/cartes/008-v1/donnees"
    carte=json.loads((lieu/"traces.json").read_text(encoding="utf-8-sig"))
    empreintes=[]
    with (lieu/"implantations.csv").open(newline="",encoding="utf-8-sig") as f:
        for ligne in csv.DictReader(f,strict=True):
            x,z,w,d,a=(float(ligne[k]) for k in ("x_est_m","y_sud_m","largeur_m","profondeur_m","angle_horaire_deg"))
            if hypot(x,z-CENTRE[1])<=RAYON:
                empreintes.append(Parcelle(ligne["type"],x,z,w,d,radians(a)))
    if Counter(t.sorte for t in empreintes)!=dict(toit=762,arbre=84,kiosque=16,portail=1):
        raise ValueError("Revoir le relevé des parcelles de Suruva")
    return carte,empreintes


def rayons(carte):
    for famille,ids in (("voies",(1,5,6)),("rues",range(15))):
        for i in ids:
            v=carte[famille][i]
            axe=[p for p in v["trace"] if hypot(p[0],p[1]-CENTRE[1])<=481.]
            if len(axe)<2 or any(hypot(a[0]-b[0],a[1]-b[1])>42. for a,b in zip(axe,axe[1:])):
                raise ValueError((famille,i))
            yield famille,i,axe,v["largeur"]


def adresses(empreintes):
    """Les volumes à porche et les accents de toiture changent au fil des anneaux."""
    voisins={}
    rng=Random(8137)
    for i,t in enumerate(empreintes):
        if t.sorte=="portail":
            continue
        if t.sorte!="toit":
            yield t,i%4,1.
            continue
        a,b=int(t.x//32.),int(t.z//32.)
        vus=[(hypot(t.x-p.x,t.z-p.z),n) for j in range(a-1,a+2) for l in range(b-1,b+2)
             for p,n in voisins.get((j,l),())]
        proches=[n for d,n in sorted(vus) if d<33.]
        candidats=list(range(N_MAISONS))
        rng.shuffle(candidats)
        k=next(n for n in candidats if n not in proches[:8])
        voisins.setdefault((a,b),[]).append((t,k))
        h=rng.uniform(.917,1.089)*(1.082 if abs(t.x)<36. else 1.)
        yield t,k,h


def mobilier(carte,empreintes):
    """Projeter les intervalles disponibles sur chaque accotement, virages compris."""
    grille=Recul(18.)
    grille.reserver(*CENTRE,48.88)
    for t in empreintes:
        grille.reserver(t.x,t.z,hypot(t.largeur,t.epaisseur)*.5+.547)
    for _,_,pts,l in rayons(carte):
        grille.voie(pts,l+.96)
    rng=Random(819)
    for famille,i,pts,l in rayons(carte):
        if famille=="rues" and i==6:
            continue
        reine=famille=="voies" and i==1
        cadence=7.92 if reine else 18.76 if i<6 else 28.63
        for j,(_,x,z,u,v) in enumerate(jalons(pts,1.71,lambda t:cadence*rng.uniform(.926,1.145))):
            if hypot(x,z-1700.)>=436.:continue
            for s in (-1,1):
                if not reine and (i+j+int(s>0))%3==1:
                    continue
                rang=(i*17+j*11+(3 if s>0 else 0))%13
                idees=("Arbre","Julienne","Marquise","Aulne","Vasque","Aulne","Julienne","Vasque",
                       "Fanal","Aulne","Marquise","Arbre","Julienne")
                quoi=idees[rang]
                if reine and j%4==0:quoi="Fanal"
                for genre in (quoi,"Vasque","Fanal"):
                    largeur={"Aulne":1.771,"Arbre":2.627,"Julienne":1.877,
                             "Vasque":.846,"Fanal":.571,"Marquise":2.813}[genre]
                    d=l*.5+largeur+.809+rng.random()*(.271 if reine else 1.53)
                    p=x-v*s*d,z+u*s*d
                    if hypot(p[0],p[1]-1700.)+largeur>443.:continue
                    if grille.libre(*p,largeur,retenir=True):
                        yield genre,*p,atan2(v,u)+(pi if s>0 else 0.),(i+j+int(s>0))%4
                        break


def tour(x,h,z):
    return BEFFROI[0]+x,PARVIS+h,BEFFROI[1]+z


def montees():
    for k in range(NIVEAUX):
        h=k*HAUTEUR
        yield [tour(1.63,h,-2.818),tour(1.63,h+HAUTEUR*.5,2.818)]
        yield [tour(-1.63,h+HAUTEUR*.5,2.818),tour(-1.63,h+HAUTEUR,-2.818)]


def marches():
    routes={"entrée":[tour(7.481,0.,-4.181),tour(1.63,0.,-4.181),tour(1.63,0.,-2.818)]}
    for i,(p,q) in enumerate(montees()):
        routes[f"volée {i}"]=[p,q]
        t=4.181 if i%2==0 else -4.181
        u=q[0]-BEFFROI[0]
        h=q[1]-PARVIS
        routes[f"palier {i}"]=[q,tour(u,h,t),tour(-u,h,t),tour(-u,h,q[2]-BEFFROI[1])]
    routes["balcon"]=[tour(1.63,19.,-2.818),tour(1.63,19.,0.),tour(4.961,19.,0.)]
    routes["nord"]=[tour(1.63,19.,-4.181),tour(0.,19.,-4.181),tour(0.,19.,-5.096)]
    def f(x,z):
        return HALLE[0]+x,PARVIS,HALLE[1]+z
    routes["halle"]=[f(-9.8,0.),f(9.8,0.)]
    routes["teinture"]=[f(0.,-8.3),f(0.,7.1)]
    routes["métier"]=[f(5.076,0.),f(5.076,-2.456)]
    axe=(0.,PARVIS,1700.)
    routes["liaison du beffroi"]=[axe,routes["entrée"][0]]
    routes["liaison de la halle"]=[axe,f(-9.8,0.)]
    routes["rose"]=[(0.,PARVIS,1745.),axe,(0.,PARVIS,1655.)]
    return routes

def bords_place(carte):
    """Des groupes de deux assises et plantations sont admis seulement entre les chaussées."""
    grille=Recul(15.)
    for _,_,pts,l in rayons(carte):
        grille.voie(pts,l+1.97)
    grille.reserver(*BEFFROI,11.27)
    grille.reserver(*HALLE,12.41)
    for s in (-1,1):
        grille.reserver(s*23.,1675.7,6.42)
    for x,z in ((-8.877,1733.78),(8.877,1733.78)):
        if grille.libre(x,z,2.14,retenir=True):
            yield "Aulne",x,z,0.,0
    for j in range(58):
        a=tau*(j+.317)/58.
        u,v=cos(a),sin(a)
        x,z=36.422*u,1700.+36.422*v
        if grille.libre(x,z,3.074,retenir=True):
            yield ("Marquise","Aulne","Julienne","Arbre")[j%4],x,z,a+pi*.5,j%3
            for s in (-1,1):
                p=x-v*s*4.771,z+u*s*4.771
                if grille.libre(*p,1.228,retenir=True):
                    yield ("Vasque" if j%2 else "Fanal"),*p,a+pi*.5,(j+s)%4
    # Les massifs bas laissent passer le regard au-dessus de l'anneau.
    for i in range(45):
        a=tau*(i+.79)/45.
        x,z=39.783*cos(a),1700.+39.783*sin(a)
        if grille.libre(x,z,1.937,retenir=True):
            yield ("Vasque","Julienne","Aulne","Julienne","Fanal")[i%5],x,z,a+pi*.5,i%4
