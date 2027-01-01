"""Rechercher les décors sans collision qui empiètent sur un passage du 005.

Le parcours physique ne rencontre que les Appuis. Ces sondes examinent
les triangles visibles, y compris si aucun sommet ne tombe dans la boîte.
Les boîtes décrivent des passages intérieurs, dans le sens du regard.
"""
from pathlib import Path
from math import sin,cos,pi
import json
import mmap
import struct
import numpy as np

from couture_002 import triangles
from gabarit_trajet import intersection, transformations as appliquer_poses
from karluin_fosse import ANGLE

RACINE=Path(__file__).resolve().parents[2]


def transformations(cle):
    registre=json.loads((RACINE/"jeu/monde/quartiers_karluin.json").read_text(encoding="utf-8"))
    return appliquer_poses(registre,cle)


def eprouver(cle,azimut,boites,origine=(0.,0.,0.),repetes=False):
    # x transversal, z dans l'axe du passage. Les coordonnées sont en mètres.
    repere=np.array([[sin(azimut),0.,-cos(azimut)],[0.,1.,0.],[-cos(azimut),0.,-sin(azimut)]])
    vus=0
    erreurs=[]
    poses=transformations(cle) if repetes else {}
    if repetes and not poses: raise ValueError(cle+" sans poses")
    with (RACINE/"jeu/art/karluin"/(cle+".glb")).open("rb") as f, mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as glb:
        n=struct.unpack_from("<I",glb,12)[0]
        doc=json.loads(glb[20:20+n])
        for o in doc["nodes"]:
            nom=o["name"]
            if "mesh" not in o or nom.startswith("Appuis"): continue
            instances=poses[nom] if repetes else [(np.eye(3),np.zeros(3))]
            for bloc in triangles(glb,nom,blocs=True):
                for axes,p in instances:
                    vus+=len(bloc)
                    t=bloc@(axes@repere)+(p-origine)@repere
                    for libelle,a,b in boites:
                        ids=intersection(t,a,b)
                        if len(ids):
                            point=t[ids[0]].round(3).tolist()
                            erreurs.append((libelle,nom,len(ids),point))
    if not vus: raise ValueError("Aucune face de décor pour "+cle)
    print(cle,vus,"triangles en vue,",len(boites),"gabarits")
    if erreurs: raise ValueError(erreurs)


def centre():
    from gabarit_trajet import Degagement
    from karluin_degres import marche,itineraire
    jeu=RACINE/"jeu"
    dossier=jeu/"art/karluin"
    plan=json.loads((jeu/"monde/karluin.json").read_text(encoding="utf-8"))
    registre=json.loads((jeu/"monde/quartiers_karluin.json").read_text(encoding="utf-8"))
    trajets={"guet":itineraire()}
    def rue(k,pts):
        trajets[k]=[(x,19.,z) for x,z in pts]
    marche(plan,lambda k,h,p:rue(k,p) if k!="gradins" else None)
    for k,ligne in plan["detours"].items():
        if k.startswith(("toile","cuir","arcade","retour")): rue(k,ligne)
    for i in [13,15,16,17,18,20,22,24]:
        rue(f"rue{i}",plan["annexes"][i])
    rue("chateau",plan["voies"][5][:19])
    test=Degagement(trajets)
    test.lire(dossier,["fanions","dais","portiques_toiles","guet"])
    test.lire(dossier,["arcades","parements","tissus","franges","etalages","boutiques",
                       "bordures","vernisseurs","futaie","citrons","clairevoie","plantations","massifs"],registre)
    test.verifier("Place et marché")


def verifier():
    centre()
    eprouver("filons",ANGLE,[
        ("Allée de l'atelier",(-7.93,.032,117.38),(8.982,1.863,120.938)),
        ("Vue entre les piliers",(-1.819,.941,111.97),(1.964,2.657,117.891)),
        ("Palier du treuil",(18.52,-3.39,115.121),(20.13,-1.693,116.417)),
        ("Quai central",(-.912,-8.633,87.512),(.912,-6.947,94.041)),
    ])
    # Même passage vérifié contre l'architecture puis contre le mobilier.
    # Dans ce repère la dernière colonne suit le nord, vers la rue.
    for cle in ("couronne","patisserie"):
        eprouver(cle,pi/2,[
            ("Seuil de la boutique",(2.381,.073,3.664),(4.44,2.127,7.369)),
            ("Porte de la galerie",(-1.102,.074,-6.79),(1.122,2.151,-2.974)),
            ("Entre les tables",(-.774,.082,-8.591),(.785,2.118,2.947)),
            ("Sortie de la galerie",(.755,.083,-7.858),(9.114,2.036,-6.822)),
            ("Vers le comptoir",(-.063,.093,1.39),(3.897,2.057,2.797)),
        ],(145.,21.78,-84.))
    for cle in ("auberge","hotellerie","banquet","couverts","faiences","rebord"):
        eprouver(cle,pi/2,[
            ("Allée centrale",(318.62,.096,-1.16),(348.466,2.245,1.08)),
            ("Façade du bar",(327.73,.096,-2.636),(335.85,2.239,-1.037)),
            ("Vers le feu",(335.103,.096,-5.951),(335.984,2.153,-1.24)),
            ("Devant le banc de l'âtre",(336.67,.096,-5.251),(339.928,1.533,-4.674)),
            ("Service",(328.889,.096,-6.715),(335.957,2.152,-5.655)),
            ("Départ de l'escalier",(345.489,.098,.61),(346.197,2.156,7.611)),
        ],(0.,38.89,3800.),cle in ("couverts","faiences"))
    for cle in ("auberge","hotellerie","chambre"):
        eprouver(cle,pi/2,[
            ("Fenêtre",(322.27,.091,-.79),(338.136,2.176,.947)),
            ("Pied du lit",(323.802,.091,-1.887),(331.817,2.241,-.269)),
            ("Devant la lunette",(322.781,.091,.315),(328.913,2.101,2.242)),
            ("Lecture",(336.077,.091,-4.881),(337.004,2.228,.97)),
            ("Lunette vers le ciel",(320.658,1.588,4.604),(322.198,2.148,5.252)),
            ("Fauteuil de droite",(339.338,.091,-4.882),(340.207,2.218,.97)),
            ("Montée",(329.166,.094,2.118),(329.958,2.209,7.358)),
        ],(0.,43.731,3800.))
    # Les douze modules utilisent le même repère. La galerie doit laisser
    # cette section libre jusque dans les joints entre les travées.
    for cle in ("arcades","parements"):
        eprouver(cle,pi/2,[
            ("Allée couverte",(-5.,.077,1.121),(5.,2.317,3.41)),
        ])
    for cle in ("tissus","franges"):
        eprouver(cle,pi/2,[
            ("Sous la tente",(-.986,.092,-3.88),(.986,2.221,3.88)),
        ])
    for cle in ("etalages","boutiques"):
        eprouver(cle,pi/2,[
            ("Devant le comptoir",(-2.6,.062,-2.1),(2.6,2.208,-.78)),
        ])


if __name__=="__main__":
    verifier()
