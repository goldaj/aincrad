"""Formations des deux rives, calculées sur les bords réels du lit du 004."""
from __future__ import annotations

import argparse
from collections import Counter
import math
from pathlib import Path
from random import Random
import tempfile

import numpy as np
from scipy.spatial import cKDTree
from secteurs_plan import Boites, ROOT, Courbe, intersections, lire, lisse
from rovia_plan import Rives, EAU, COTE, DEMI, NB, RAYON, BUTTE, VILLE, YOFEL, COURS

DOSSIER=ROOT/"jeu/monde"
PI=math.pi
TAU=math.tau


def frange(plan):
    """La trame d'échantillonnage suit la longueur effective des deux rives."""
    points=[]
    for k,a,b,n in intersections(DOSSIER,"rovia",plan,EAU):
        longueur=np.linalg.norm(b-a,axis=1)
        if not len(longueur): continue
        r=np.random.default_rng(4113+1129*k)
        axe=longueur.cumsum()
        distance=np.arange(r.uniform(.0,.28),axe[-1],.28)
        if not len(distance): continue
        i=np.searchsorted(axe,distance)
        q=(a[i]+(b[i]-a[i])*((distance-axe[i])/longueur[i]+1.)[:,None])
        points.append(np.column_stack((q,n[i])))
    arr=np.vstack(points)
    g=arr[:,:2]
    norme=arr[:,2:]
    # Lisser en plan sans confondre les lèvres opposées d'une passe.
    voisins=cKDTree(g)
    d,indices=voisins.query(g,k=10)
    meme_face=(norme[:,None,:]*norme[indices]).sum(axis=2)>.35
    v=(norme[indices]*meme_face[:,:,None]).sum(axis=1)
    v/=np.linalg.norm(v,axis=1)[:,None]
    return g,v,voisins


def choisir(g,n,voisins,rives):
    """Écarter les seuils accessibles, les plages et les quais de l'atlas."""
    x,z=g.T
    ilot=np.hypot(x+1080.,z+4140.)
    ville=np.maximum(abs(x-1040.),abs(z+2920.))
    entree=ilot<189.
    choix=(ilot>39.) & ((ilot>48.) | (z> -4116.) | (x< -1115.))
    choix &= (ville>336.) & (np.hypot(x,z)<RAYON-12.)
    choix &= (np.hypot((x-2610.)*.83,z-2690.)>187.)
    choix &= (np.hypot((x+2900.)*.69,z-2970.)>162.)
    choix &= (np.hypot(x-1891.,.51*(z-2730.))>76.)
    # Les abords directs des ports et des accès piétons seront composés à la main.
    for cx,cz,d in [(-240,4310,41.),(-580,3850,54.),(-3160,-1460,30.),(2960,850,78.),
                    (1348,-2920,33.),(-520,450,42.),(-2035,1604,137.),(-2760,-3220,125.)]:
        choix &= np.hypot(x-cx,z-cz)>d
    inondable=np.full(len(g),300.)
    for i in [1,2,11]:
        indices=rives.courbes[i].index.query(g)[0]
        if i==11: choix &= (indices>9.6)
        inondable=np.minimum(inondable,indices)
    etroit=(inondable<3.19) | (np.hypot(x+830.,z+3680.)<26.)
    pas=np.where(etroit,1.53,np.where(entree,2.127,5.16+.62*np.cos(z*.07)))
    ok=choix.copy()
    r=np.random.default_rng(41109)
    selection=[]
    for i in r.permutation(np.flatnonzero(choix)):
        if not ok[i]: continue
        selection.append(i)
        prox=np.array(voisins.query_ball_point(g[i],pas[i]*r.uniform(.82,1.232)))
        ok[prox[(n[prox]*n[i]).sum(axis=1)>.236]]=False
    ids=np.asarray(selection)
    return g[ids],n[ids],pas[ids],etroit[ids]


def profils(g,n,rives):
    """Relever la falaise derrière chacun des bouquets, liaison par liaison."""
    cases=np.floor((g+DEMI)/COTE).astype(int)
    index=cases[:,1]*NB+cases[:,0]
    dist=np.array([.67,1.89,3.8,6.1,10.7,14.7,19.1,27.])
    y=np.zeros((len(g),len(dist)))
    for k in np.unique(index):
        ids=np.where(index==k)[0]
        q=g[ids,None,:]-n[ids,None,:]*dist[None,:,None]
        h,_,_=rives.hauteurs(q.reshape(-1,2))
        y[ids]=h.reshape(-1,len(dist))
    return y


def table(jeu,r,x,z,y,a,w,h,d,motif,limite=0):
    jeu.placer("pierres","Falaise%d"%motif,x,y,z,a,(w,h,d),limite)


def bouquet(jeu,r,q,y,a,taille,genre,vert=True):
    x,z=q
    if vert:
        # Le dessous de ces fougères se voit depuis la première barque.
        # La roche humide y reçoit le reflet de l'eau au bas des deux passes.
        ilot=(x+1080.)**2+(z+4140.)**2<75.**2
        modele="VireHumide%d" if ilot else "Vire%d"
        jeu.placer("fougeres",modele%r.randrange(4),x,y,z,a,(taille*.981,taille*1.325,taille*.946),205)
    if r.random()<.54:
        jeu.placer("fougeres","Palmure%d"%r.randrange(3),x,y+.117,z,a,taille*.941,99)
    if r.random()<(1. if not vert else .77):
        k=5 if genre=="ferrugineux" else (2 if genre=="ombre" else r.randrange(5))
        e=taille*r.uniform(.747,1.227)
        jeu.placer("frondes","Canop%d"%k,x,y-.086,z,a+r.uniform(-.63,.93),(e,e*.632,e*.934),607)


def falaises(sortie,g,n,pas,etroit,hauteurs,libres):
    residus=Boites()
    r=Random(3112004)
    for k,(p,v) in enumerate(zip(g,n)):
        x,z=p
        # Préserver le tirage des autres vallées quand un appui est dégagé.
        # Les pierres du bord et leurs plantes doivent céder la même place.
        jeu=residus if libres[k] else sortie
        a=math.atan2(v[1],v[0])-PI*.5
        u=np.array([v[1],-v[0]])
        y=hauteurs[k]
        si=pas[k]
        sommet=max(y[:7])
        gorge=math.hypot(x+1080,z+4140)<712.
        if sommet<4.: continue
        bleu=math.hypot(x,z+170)<268.
        basaltique=525.<x<2260. and 1300.<z<2712.
        biome="ombre" if bleu or basaltique else ("ferrugineux" if x< -2750 else "claire")
        e=etroit[k]
        largeur=si*r.uniform(1.16,1.66)
        h=max(3.2,min(sommet,r.uniform(3.7,10.6)+2.57*math.sin(.083*x+.087*z)))
        no=0 if not basaltique else 6
        nb=6 if not basaltique else 9
        decouverte=r.random()
        if not e and not gorge and decouverte<.113: continue
        decale=r.uniform(-.683,.536) if not e else r.uniform(-.066,.054)
        for j in range(3):
            if j==0:
                haut=h
                bas=-1.071
                epaisseur=r.uniform(.614,.813) if e else r.uniform(3.61,8.713)
                debord=-.038 if e else r.uniform(.11,1.74)
            elif j==1:
                if sommet<h+1.6: break
                bas=h-r.uniform(2.117,3.693)
                haut=sommet*r.uniform(.496,.783)
                if haut<bas+1.42: break
                epaisseur=r.uniform(1.957,3.111) if e else r.uniform(5.43,10.814)
                debord=-.806 if e else (1.187 if gorge else -1.32 if y[2]>8. else -3.147)
            else:
                if sommet<11.: break
                bas=haut-r.uniform(3.829,6.918)
                haut=sommet+r.uniform(-2.31,5.44)
                epaisseur=r.uniform(3.767,6.48) if e else r.uniform(5.45,12.436)
                debord=-1.28 if e else (-.37 if gorge else -6.863 if y[2]>8. else -8.13)
            taille=haut-bas
            if taille<=.67: break
            centre=p+v*(debord-epaisseur*.499)+u*decale
            orientation=a+r.uniform(-.084 if e else -.237,.084 if e else .237)
            motif=r.randrange(no,nb)
            # Sous la rampe en encorbellement du port, garder le soubassement
            # et sa végétation. L'assise haute s'écarte au passage du tablier.
            appui=jeu
            if (3750.<centre[0]<3765. and 820.<centre[1]<848. and haut>33.41):
                appui=residus
            table(appui,r,*centre,bas,orientation,largeur,taille,epaisseur,motif)
            if r.random()<(.41 if basaltique else (.917 if gorge else .731)):
                pt=centre+v*(epaisseur*.414)+u*r.uniform(-.26,.26)*largeur
                grosseur=r.uniform(.577,1.046) if e else r.uniform(.844,2.027)
                bouquet(appui,r,pt,haut-taille*.05,a,grosseur,biome,r.random()<.56)
                if not e and r.random()<.613:
                    bouquet(appui,r,pt+u*(largeur*.341),haut-taille*.047,a,grosseur*.832,biome,False)
        if e or gorge: continue
        if r.random()<.424:
            q=p+v*r.uniform(.391,3.601)+u*r.uniform(-1.2,2.644)
            b=r.uniform(.411,2.631)
            table(jeu,r,*q,-.389,a+r.uniform(-1.,1.),b,r.uniform(1.39,3.087),b*.914,r.randrange(no,nb),278)
        if r.random()<.019 and not basaltique and sommet>18.:
            largeur=r.uniform(1.121,3.975)
            chute=max(7.,h*1.056)
            base=p+v*.93
            jet=r.uniform(1.294,3.769)
            jeu.placer("torrents","Cascade0",*coord(base,.813),a,(largeur,chute,jet),451)
            t=base+v*jet
            jeu.placer("torrents","EcumePlaque",*coord(t,1.054),a,(largeur,.963,largeur*1.136),451)
            jeu.placer("torrents","Brumisation",*coord(t,1.361),a,(largeur*.832,largeur*.641,largeur*.96),355)


def coord(q,h):
    return q[0],h,q[1]


def fabriquer(sortie):
    plan=lire(DOSSIER/"rovia.json")
    rives=Rives()
    jeu=Boites()
    g,n,voisins=frange(plan)
    print("Bords relevés",len(g),flush=True)
    g,n,pas,etroit=choisir(g,n,voisins,rives)
    print("Points d'ancrage",len(g),flush=True)
    y=profils(g,n,rives)
    # Un même élargissement de sécurité pour les culées d'un pont,
    # les embarcadères et les chemins au bord d'une vasque.
    chemins=np.vstack([rives.courbes[i].p for i in [12,13,14,15,17]])
    # La lèvre et son retrait sont distincts. En profondeur, un bloc
    # de la dernière assise atteint encore le sentier à 22 m de l'eau.
    libres=cKDTree(chemins).query(g)[0]<24.6
    falaises(jeu,g,n,pas,etroit,y,libres)
    jeu.ecrire(sortie)
    print(jeu.n,"poses sur",len(jeu.cellules),"cellules",sortie.stat().st_size,"octets")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verifier",action="store_true")
    args=parser.parse_args()
    cible=DOSSIER/"rovia_berges.bin"
    with tempfile.TemporaryDirectory() as dossier:
        temp=Path(dossier)/cible.name
        fabriquer(temp)
        if args.verifier:
            if cible.read_bytes()!=temp.read_bytes(): raise ValueError(f"{cible.name} à régénérer")
        else: temp.replace(cible)
