"""Suribus. Gabarits et contacts des deux rues sur l'eau, des cinq ponts,
du logis et du belvédère. Utiliser après stachion_blender.py -- . quais.
"""
import json
from pathlib import Path
import sys

import numpy as np
from shapely import convex_hull, multipoints

from degagements_quartiers import instances, degagements, profil
from stachion_auberge_controle import rencontre, verifier_trajet
from stachion_place_controle import scene_assets, RACINE
from surfaces import surfaces, verifier_surfaces
from relief_jeu import Relief


Y = 2.227
PAS = 4.12


def pont(x,y,z):
    a = np.hypot(1.,.064)
    return np.array([707.+(x+.064*z)/a,Y+y,-2760.+(z-.064*x)/a])


def balcon(x,y,z):
    return np.array([805.+x,Y+y,-2880.+z])


def ligne(chemin,pas=.5):
    q = np.array(chemin)
    return np.vstack([np.linspace(a,b,1+int(np.ceil(np.linalg.norm(b-a)/pas))) for a,b in zip(q,q[1:])])


def verifier(racine,export):
    jeu = export/"jeu"
    dossier = jeu/"art/stachion"
    chantier = json.loads((jeu/"monde/quartiers_stachion.json").read_text(
        encoding="utf-8"))["chantiers"]["QuaisStachion"]
    plan = json.loads((racine/"docs/cartes/006-v1/donnees/traces.json").read_text(encoding="utf-8-sig"))
    rues = plan["rues"]
    relief = Relief(racine,"stachion")
    banques = sorted(set(chantier["lots"])|set(chantier["instances"]))
    scene_assets.audit(dossier,{"schema":"scene-3d/1","glb":[cle+".glb" for cle in banques],
                "attributes":["POSITION","NORMAL","TEXCOORD_0","TEXCOORD_1","COLOR_0"]})
    appuis,volumes = {},[]
    for cle in chantier["lots"]:
        source = dossier/(cle+".glb")
        verifier_surfaces(source)
        contacts=[]
        for nom,pts,indices,_ in surfaces(source):
            f = pts[indices].astype(float)
            if nom.startswith("Appuis"):
                contacts.append(f)
            else:
                volumes.append(f)
        appuis[cle] = np.concatenate(contacts)
    ferrures=[]
    for nom,contact,f in instances(jeu,"stachion","QuaisStachion"):
        assert not contact, "Garder les contacts sur le profil exact de la crête"
        v = f.reshape(-1,3)
        if v[:,1].min()<Y+2.18 and v[:,1].max()>Y+.111:
            ferrures.append(convex_hull(multipoints(v[:,::2])))
    # Les voies cintrées sont mesurées à part. Ici on vérifie les deux
    # chemins sur berge, y compris les poses recomposées depuis le registre.
    berges = np.concatenate([f for cle,f in appuis.items() if cle.startswith("suribus_berge")])
    axes = [(f"quai {i}",rues[i]["trace"],3.) for i in (32,43)]
    def empreintes(v,sol,pied,tete):
        y=v[:,:,1]
        f=v[(y.min(axis=1)<sol+tete)&(y.max(axis=1)>sol+pied)&(v[:,:,0].min(axis=1)<740.),:,::2]
        return convex_hull(multipoints(f))
    for mode,groupes in (("appuis",appuis.values()),("décor",volumes)):
        obstacles=np.concatenate([empreintes(v,Y,.115,2.14) for v in groupes]+[np.asarray(ferrures)])
        print(mode,degagements(obstacles,axes),flush=True)
    prises=0
    for i in (32,43):
        pts=ligne(rues[i]["trace"])
        derive=np.gradient(pts,axis=0)
        # Les sommets communs aux segments apparaissent deux fois.
        assert (np.linalg.norm(derive,axis=1)>.0001).all()
        lateral=np.column_stack([derive[:,1],-derive[:,0]])/np.linalg.norm(derive,axis=1)[:,None]
        for dx in (-3.,0.,3.):
            trajet=pts+lateral*dx
            mesure=profil(berges,trajet,-30.,Y+.15)
            manques=trajet[abs(mesure-Y)>.004]
            assert all(abs(relief.hauteur(x,z)-Y)<.046 for x,z in manques), (i,dx,"rive découverte")
            prises+=len(trajet)
    tout = np.concatenate([v for cle,v in appuis.items() if cle.startswith(("arche","suribus_"))])
    def franchissement(faces,axe,y,rayon):
        # Le gabarit suit les segments du dos-d'âne. À chaque segment,
        # tester les joues et les garde-corps au-dessus de la pente locale.
        traj=np.column_stack([axe[:,0],y,axe[:,1]])[::3]
        for a,b in zip(traj,traj[1:]):
            x,h,z=b-a
            l=np.hypot(x,z)
            if l<.001:
                continue
            t=np.array([x,0.,z])/l
            v=np.array([-z,0.,x])/l
            bandes=(faces-a)@np.array([t,[0.,1.,0.]-t*h/l,v]).T
            assert not rencontre(bandes,np.array([0.,.132,-rayon]),
                                 np.array([l,2.1,rayon])),("franchissement obstrué",a,b)
    for i in (28,29,30,31,38,39,40,41,42,50,52,53,54,55,"pont"):
        if i=="pont":
            points=plan["ponts"][0]["trace"]
            rayon=2.12
        else:
            points=rues[i]["trace"][:2]
            rayon=rues[i]["largeur"]*.5-.216
        pts=ligne(points,.214)
        pts=pts[(pts[:,0]>655.)&(pts[:,0]<733.)]
        t=np.array(points[1])-points[0]
        t=t/np.linalg.norm(t)
        for dx in (-rayon,0.,rayon):
            q=pts+dx*np.array([-t[1],t[0]])
            proche=tout[(tout[:,:,2].max(axis=1)>=q[:,1].min()-.01)&
                         (tout[:,:,2].min(axis=1)<=q[:,1].max()+.01)]
            sol=profil(proche,q,-100.,Y+1.54)
            for k in np.flatnonzero(sol<0.):
                sol[k]=relief.hauteur(*q[k])
            assert sol.min()>2.17 and np.max(np.abs(np.diff(sol)))<.114, (i,dx,sol.min(),np.max(np.abs(np.diff(sol))))
            if dx==0. and (i=="pont" or i<=31):
                franchissement(proche,q,sol,rayon-.077)
            prises+=len(q)
    print("Sols des quais, des cinq ponts et des amorces de rue",prises)
    maison=np.concatenate([appuis["arche_habitee"],appuis["maison_suribus"],berges])
    auberge=np.concatenate([appuis["auberge_balcons"],appuis["salons_des_balcons"]])
    haut=5.51
    visite=[pont(14.03,0.,-15.98),pont(14.03,haut,-1.7),pont(14.03,haut,0.),
            pont(9.71,haut,0.),pont(9.71,haut,2.25),pont(-11.,haut,2.25)]
    marches=verifier_trajet(maison,visite,tete=1.96,rayon=.357,pas=.10)
    marches+=verifier_trajet(maison,[pont(9.78,haut,-.77),pont(-9.35,haut,-.77)],tete=1.96,pas=.10)
    visite=[balcon(-13.35,0.,.42),balcon(-7.09,0.,.42),balcon(-7.09,0.,-7.55)]
    for k in range(4):
        z=-7.55 if k%2==0 else -4.83
        s=1 if k%2==0 else -1
        if k:
            visite.append(balcon(-7.09*s,PAS*k,z))
        visite.extend([balcon(-5.85*s,PAS*k,z),balcon(5.85*s,PAS*(k+1),z),balcon(7.09*s,PAS*(k+1),z)])
    visite.extend([balcon(-7.09,PAS*4,7.866),balcon(-12.013,PAS*4,7.866)])
    marches+=verifier_trajet(auberge,visite,tete=1.96,rayon=.357,pas=.10)
    print("Passages vers les chambres et le belvédère",marches,"prises d'appui")


if __name__=="__main__":
    base=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else RACINE
    verifier(base,Path(sys.argv[2]).resolve() if len(sys.argv)>2 else base)
