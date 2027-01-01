"""Arcades, huit rayons et quatre rues circulaires. X vers l'est, Z vers le sud."""
import csv
from collections import Counter
import json
from math import hypot,cos,sin,tau,atan2,radians
from random import Random
from lexio_ville_plan import Parcelle,adresses

CENTRE=(-2270.,2700.)
SOL=15.
R=210.
BATI="pramio_arcades"
POTS="pramio_etalages"
VERG="pramio_vergers"
ORN="pramio_details"
PRES="pramio_seigles"
APP=(BATI,POTS,VERG)
LAC=(-2520.,3320.)
PLANCHER=1.61
BIF=(-2313.,2942.)
GREVE=((-2301.66,2907.6),BIF,(-2341.,2971.),(-2354.,2997.),(-2353.,3016.),(-2350.,3028.))
CRETE=(BIF,(-2294.,2962.),(-2278.,2988.),(-2287.,3012.),(-2288.,3040.),(-2287.,3051.))
PORT=((-2350.,3028.),(-2350.,3056.),(-2350.,3071.),(-2359.,3071.),(-2365.,3071.),
      (-2370.18,3071.),(-2370.18,3072.12))


def lire(racine):
    f=racine/"docs/cartes/007-v1/donnees"
    plan=json.loads((f/"traces.json").read_text(encoding="utf-8-sig"))
    empreintes=[]
    with (f/"implantations.csv").open(newline="",encoding="utf-8-sig") as file:
        for ligne in csv.DictReader(file,strict=True):
            x,z,l,p,a=(float(ligne[k]) for k in ("x_est_m","y_sud_m","largeur_m","profondeur_m","angle_horaire_deg"))
            if hypot(x-CENTRE[0],z-CENTRE[1])<R:
                empreintes.append(Parcelle(ligne["type"],x,z,l,p,radians(a)))
    if Counter(t.sorte for t in empreintes)!=dict(toit=130,kiosque=2,arbre=11,portail=1):
        raise ValueError("Revoir les assiettes de Pramio")
    return plan,adresses(empreintes)


def rues(plan):
    for i in range(55,67):
        t=plan["rues"][i]
        yield i,t["trace"],t["largeur"]
    t=plan["voies"][2]
    yield 2,[q for q in t["trace"] if hypot(q[0]-CENTRE[0],q[1]-CENTRE[1])<234.],t["largeur"]


def distance(x,z,a,b):
    dx,dz=b[0]-a[0],b[1]-a[1]
    u=min(1.,max(0.,((x-a[0])*dx+(z-a[1])*dz)/(dx*dx+dz*dz)))
    return hypot(x-(a[0]+u*dx),z-(a[1]+u*dz))


class Recul:
    """Réserver les rues et les vraies boîtes, même lorsqu'elles sont tournées."""
    def __init__(self,plan,parcelles):
        self.traits=[(a,b,l*.5) for i,t,l in rues(plan) for a,b in zip(t,t[1:])]
        for t in (GREVE,CRETE):
            self.traits.extend((a,b,2.416) for a,b in zip(t,t[1:]))
        self.parcelles=[(f.x,f.z,f.largeur*.5+.627,f.epaisseur*.5+1.342,cos(f.angle),sin(f.angle))
                        for f,_,_ in parcelles]
        self.poses=[]

    def libre(self,x,z,r):
        for a,b,l in self.traits:
            if min(a[0],b[0])-r-l<=x<=max(a[0],b[0])+r+l and distance(x,z,a,b)<l+r:
                return False
        for a,b,l,t,c,s in self.parcelles:
            dx,dz=x-a,z-b
            if abs(dx)>l+t+r or abs(dz)>l+t+r: continue
            if hypot(max(0.,abs(dx*c+dz*s)-l),max(0.,abs(dz*c-dx*s)-t))<r:
                return False
        return not any((x-a)**2+(z-b)**2<(r+h)**2 for a,b,h in self.poses)

    def placer(self,x,z,r):
        if not self.libre(x,z,r):
            return False
        self.poses.append((x,z,r))
        return True


def creux(recul):
    """Le pas angulaire change à chaque couronne, sans semis sur les axes."""
    rng=Random(27570)
    for r,n in ((31.,38),(50.,52),(68.,57),(92.,84),(112.,91),(132.,103),
                (151.4,109),(174.,133),(191.,145)):
        for i in range(n):
            angle=tau*(i+rng.uniform(-.29,.29))/n
            x=CENTRE[0]+r*cos(angle)
            z=CENTRE[1]+r*sin(angle)
            if r<=32. and rng.random()<.54:
                continue
            if r>38. and rng.random()<.44:
                continue
            for typ,d in (("Clos",3.819),("Cyp",2.009),("Fanal",.789)):
                if typ=="Fanal" and rng.random()<.432: break
                if recul.placer(x,z,d):
                    yield typ,x,z,atan2(z-CENTRE[1],x-CENTRE[0])+tau*.25,i%3
                    break
