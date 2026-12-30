"""Calage des jardins suspendus et des trois chutes sur le terrain de la promenade."""
from __future__ import annotations

import json
from math import cos, sin, sqrt, hypot, pi
from pathlib import Path
import random
import sys
import numpy as np

from terrain import Terrain, MONDE, local
from eaux import COURS, m
from escales import TABLES, AIGUILLES, BASSIN, SAUTS, profil
from dalhari import Parcours, arrondir, pivoter
from flore_especes import ARBRES
from prairie_ouest import peupler

GRAINE = 61023


def bosquets(nom,w,d):
    """Secteurs de plantation et trouées. Les contre-allées restent libres."""
    groupes = {
        "Sources": (0,1,2,4,11,12,13,14,18),
        "Astronome": (8,8,9,10,10,1,13),
        "Verger": (15,16,16,16,17,17,19),
    }
    rng = random.Random(GRAINE+int(w))
    retenus = []
    for _ in range(round(w*d*.29)):
        x,z = rng.uniform(-w,w),rng.uniform(-d,d)
        if nom=="Verger" and x<-8:
            x,z = round(x/6.7)*6.7,round(z/6.45)*6.45
        courbe = hypot(x/w,z/d)
        if courbe>.924 or courbe<.31 or .52<courbe<.65:
            continue
        if min(abs(x),abs(z))<5.4 or abs(abs(x*d/w)-abs(z))<4.2:
            continue
        if nom=="Sources" and (abs(x)<26 and z>10 or z>18.73 or x<57.):
            continue
        if nom=="Verger" and (abs(x)<17. and abs(z)<21.):
            continue
        if nom=="Sources" and z>0 and x>12 and courbe>.69 and rng.random()<.814:
            continue
        if nom=="Astronome" and x<-14 and z<0:
            continue
        genre = rng.choice(groupes[nom])
        if nom=="Sources" and z>11 and abs(x)<23.:
            genre=rng.choice([11,12,13])
        especes=ARBRES[genre]
        r = rng.uniform(1.25,2.77 if nom=="Sources" else 3.8) if nom!="Verger" else rng.uniform(1.56,2.77)
        h = min(r*rng.uniform(.814,1.21),13.3/especes.hauteur)
        if any(hypot(x-u,z-v)<(r+q)*.801+.62 for _,u,v,q,*_ in retenus):
            continue
        retenus.append([especes.nom,*arrondir(x,z,r,h,rng.uniform(-pi,pi),
                          h*especes.hauteur,max(r*especes.tronc,.086))])
    return retenus


def fleurs(nom,w,d,arbres):
    """Massifs sur la terre des jardins, à l'écart de leurs axes de marche."""
    tons = {
        "Verger": ("Trefle","Anemone","Pavot","Pavot"),
        "Astronome": ("Bruyere","Aster","Anemone","Aster"),
        "Sources": ("Iris","Anemone","Iris","Fougere","Digitale"),
    }
    hauteurs = {"Trefle":.22, "Anemone":.36, "Pavot":.54, "Bruyere":.76,
                "Aster":.61, "Iris":1.1, "Fougere":.69, "Digitale":1.29}
    r = random.Random(GRAINE+int(w)*77)
    emplacements = []
    def planter(f,x,z,t):
        rho = hypot(x/w,z/d)
        if rho>.943 or abs(rho-.583)*d<2.58 or min(abs(x),abs(z))<2.29:
            return
        if abs(abs(x*d/w)-abs(z))<3.36 or hypot(x,z)<13.7:
            return
        if nom=="Verger" and abs(x)<15.95 and abs(z)<12.63:
            return
        if nom=="Sources" and (z>32. or abs(x)<6.71 and z>14 or hypot(x,z-26.76)<8.61 or
                               hypot(abs(x)-15.8,abs(z+4.25)-13.6)<2.78 or hypot(x,z+4.25)<13.3):
            return
        if any((x-a[1])**2+(z-a[2])**2 < (a[7]+.57)**2 for a in arbres):
            return
        if any((x-a[1])**2+(z-a[2])**2 < .113 for a in emplacements):
            return
        h = t*r.uniform(.913,1.28)
        emplacements.append([f,*arrondir(x,z,t,h,r.uniform(-pi,pi),h*hauteurs[f])])

    for i in range(8):
        # La pente colorée suit un rayon oblique aux Sources, la bordure
        # d'orbite chez l'astronome et des bouquets plus libres au verger.
        a = (i+r.uniform(.347,.631))*pi/4
        for j in range(4 if nom=="Sources" else 3):
            m = r.choice(tons[nom])
            l = (.29+.192*j if nom=="Sources" else
                 [.36,.49,.671][j] if nom=="Astronome" else r.uniform(.32,.844))
            for k in range(r.randint(12,21)):
                b = a+r.uniform(-.135,.135)
                h = l+r.gauss(0,.026)
                planter(m,w*h*cos(b),d*h*sin(b),r.uniform(.74,1.36))
    if nom=="Sources":
        for signe in (-1,1):
            for k in range(17):
                x = signe*(7.58+r.uniform(.0,1.27))
                z = 24.+k*3.47
                f = r.choice(("Iris","Fougere","Iris","Digitale"))
                for j in range(r.randint(5,12)):
                    planter(f,x+r.gauss(0,.58),z+r.uniform(-1.22,1.73),r.uniform(.729,1.26))
    return emplacements


def construire(sortie=MONDE):
    t = Terrain(sortie)
    pistes = Parcours()
    sites, chutes, exclusions = {}, {}, []
    for nom,(x,z,y,w,d,h,b) in TABLES.items():
        u,v = local(x,z)
        sites[nom] = dict(centre=[u,v],y=y,w=w,d=d,h=h,b=b,rayon=max(w,d)+3,genre="table",arbres=bosquets(nom,w,d))
        sites[nom]["fleurs"] = fleurs(nom,w,d,sites[nom]["arbres"])
    x,z,y,_,d,_,_ = TABLES["Sources"]
    def chute(nom,x,z,y,bas,angle,largeur,vitesse,arc):
        portee = vitesse*sqrt(2*(y-bas)/9.81)
        chutes[nom] = dict(origine=arrondir(*local(x,z)), y=round(y,4), bas=round(bas,4),
                            a=round(angle,6), largeur=largeur, vitesse=vitesse, arc=arc,
                            contact=arrondir(*local(x-sin(angle)*portee,z+cos(angle)*portee)))
    # La lèvre s'élargit en aval. Le déversoir garde l'axe du canal.
    # Une composante transversale emporte les filets vers l'est.
    chute("Sources",x,z+d-.22,y+.18,BASSIN[4],0,15.24,.93739,True)
    chutes["Sources"]["derive"]=5.315
    chutes["Sources"]["contact"][0]=round(chutes["Sources"]["contact"][0]+5.315,4)
    # Les cinq groupes vus dans la prairie sont près du sol, à part des jardins.
    for i,(x,z,w) in enumerate(AIGUILLES):
        r = random.Random(GRAINE+17*i)
        pieces = []
        for j in range(10):
            a = j*2.399
            if j<3:
                u,v,h,rayon = ((x,z,.44,.144),(x,z-w*.31,.31,.101),(x-w*.12,z-w*.71,.235,.093))[j]
            else:
                u,v = x+cos(a)*w*r.uniform(.22,.6), z+sin(a)*w*r.uniform(.17,.61)
                h,rayon = r.uniform(.027,.14),r.uniform(.019,.065)
            h*=w
            rayon*=w
            if not pistes.libre(u,v,rayon*1.41,rayon*1.41,0,3.8):
                continue
            sol = t.altitude(*local(u,v))
            pieces.append([r.getrandbits(30),*arrondir(u-x,v-z,sol-.39,rayon,h+.39,a)])
            exclusions.append(arrondir(*local(u,v),rayon*1.19,rayon*1.19,a))
        sites[f"Aiguille_{i}"] = dict(centre=list(local(x,z)),y=0.,rayon=w+3,pieces=pieces,genre="aiguille")
    # Les hauteurs des berges sont lues après l'incision de chaque déversoir.
    for i,nom in enumerate(SAUTS):
        x,z,haut,bas,a,largeur=profil(COURS,m,nom)
        chute(nom,x,z,haut+.105,bas,a,largeur,7.85,False)
        pieces=[]
        r=random.Random(GRAINE+197+i)
        for k in (-1,1):
            for j in range(-4,7):
                w = r.uniform(1.34,4.28)
                dx = k*(.5*largeur+1.83+r.uniform(-.85,1.8))
                dz = 2.92*j+3.1
                u,v=pivoter(dx,dz,a)
                sol = t.altitude(*local(x+u,z+v))
                semelle=min(sol-.8,bas-1.6)
                plafond=max(sol+r.uniform(.58,2.6),haut+min(2.,(6.-dz)*.55)+r.uniform(-1.3,1.5))
                pieces.append([r.getrandbits(30),*arrondir(u,v,semelle,w,plafond-semelle,a+r.uniform(-.6,.6))])
                exclusions.append(arrondir(*local(x+u,z+v),w*1.23,w*1.17,a))
            for j in range(9):
                w=r.uniform(.48,2.16)
                u,v=pivoter(k*r.uniform(.21,.64)*largeur,r.uniform(11,24),a)
                sol=t.altitude(*local(x+u,z+v))
                semelle=min(sol-.2,bas-1.1)
                pieces.append([r.getrandbits(30),*arrondir(u,v,semelle,w,bas-semelle+r.uniform(.08,1.15),a)])
                exclusions.append(arrondir(*local(x+u,z+v),w*1.21,w*1.16,a))
        sites[nom]=dict(centre=arrondir(*local(x,z)),y=0.,rayon=42.,pieces=pieces,genre="chute")
    peupler(sites)
    for p in sites.values():
        u,v=p["centre"]
        assert hypot(u-2834,v+218)<5000-p["rayon"]
        if p["genre"]=="table":
            # La pointe des deux familles se décale aussi dans le sens Z.
            facteur=.26 if "pres" in p else .226
            sol=t.altitude(u+p["b"],v-facteur*p["b"])
            assert sol+7 < p["y"]-p["h"]-(0. if "pres" in p else .46), (p["centre"],sol,p["y"]-p["h"])
            assert p["y"] + max(14.,max((a[6] for a in p['arbres']),default=0.)) < 95
    contenu=dict(format="aincrad.tables/1",graine=GRAINE,sites=sites,chutes=chutes,exclusions=exclusions)
    (sortie/"tables.json").write_text(json.dumps(contenu,ensure_ascii=False,separators=(",",":"))+"\n",
                                      encoding="utf-8",newline="\n")
    print(len(sites),"sites dont",sum(p["genre"]=="table" for p in sites.values()),"tables,",len(chutes),"chutes,",len(exclusions),"affleurements")


if __name__=="__main__":
    construire(Path(sys.argv[1]) if len(sys.argv)>1 else MONDE)
