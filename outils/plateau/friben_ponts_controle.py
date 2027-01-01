"""Essai des ponts du 008. Utilise les triangles de contact et les ornements visibles."""
import csv
import json
from pathlib import Path
import sys
import numpy as np
from stachion_place_controle import RACINE,scene_assets
from stachion_auberge_controle import verifier_trajet
from galeries_controle import Chemins
from degagements_quartiers import instances
from surfaces import surfaces,verifier_surfaces
from relief_jeu import Relief
import friben_ponts_plan as plan


def charger(jeu):
    dossier=jeu/"art/friben"
    f=json.loads((jeu/"monde/quartiers_friben.json").read_bytes())["chantiers"]["PontsFriben"]
    lots=sorted(set(f["lots"])|set(f["instances"]))
    scene_assets.audit(dossier,{"schema":"scene-3d/1","glb":[cle+".glb" for cle in lots],
                      "attributes":["POSITION","NORMAL","TEXCOORD_0","TEXCOORD_1","COLOR_0"]})
    for cle in f["lots"]:
        fichier=dossier/(cle+".glb")
        verifier_surfaces(fichier)
        for obj,sommets,indices,_ in surfaces(fichier):
            yield obj,obj.startswith("Appuis"),sommets[indices]
    yield from instances(jeu,"friben","PontsFriben")


def garde_des_portes(données):
    with (données/"implantations.csv").open(newline="",encoding="utf-8-sig") as f:
        portails={(float(q["x_est_m"]), float(q["y_sud_m"])):(float(q["largeur_m"]),float(q["profondeur_m"]))
                  for q in csv.DictReader(f) if q["type"]=="portail"}
    for i in range(2):
        s,z,w=plan.portes(i)
        if portails[(0.,z)]!=(w,3.):raise ValueError("Gabarit des portes de l'anneau")


def contrôler_terrain(d,sol,t):
    voie=plan.normaliser(d)["voies"][t.voie]
    if abs(sol.plan["niveau_eau"]-plan.EAU)>.001:raise ValueError("Cote de la nappe")
    if voie!=sol.plan["voies"][t.voie]:raise ValueError("Tracé différent du disque")
    z=plan.portes(t.nord)[1]
    for x in (-11.,-7.,0.,7.,11.):
        for a in range(-16,17):
            assert abs(sol.hauteur(x,z+a)-plan.CULÉE)<.031,(x,z+a)
    n=0
    for s in t.sections(.619):
        for k in (-t.r+.074,0.,t.r-.074):
            x,y,z=t.section(s,k)
            h=sol.hauteur(x,z)
            assert h-y<.041,(x,y,z,h,"relief haut")
            if min(s,t.longueur-s)<4.:
                assert abs(h-plan.CULÉE)<.031,(x,h,z,"culée")
            n+=1
    return n


def verifier(racine,disque,données=None):
    données=données or RACINE/"docs/cartes/008-v1/donnees"
    d=json.loads((données/"traces.json").read_bytes())
    garde_des_portes(données)
    ponts=[plan.Travee(d,i) for i in range(2)]
    if disque is not None:
        terrain=json.loads((disque/"friben.json").read_bytes())
        sol=Relief.depuis_disque(disque/"friben.bin",terrain)
        for k in (9,10,21,22):
            nom=terrain["stations"][k][4]
            attendu=plan.POSÉS[nom]
            if "poses" in terrain and tuple(terrain["poses"][k])!=attendu:
                raise ValueError(f"{nom} · pose du départ différente")
        print(sum(contrôler_terrain(d,sol,t) for t in ponts),"sondes sur le relief du jeu")
    pont=Chemins([(t.cle,t.axe_utile(),t.libre,3.126) for t in ponts])
    portes=[]
    for i in range(2):
        s,z,w=plan.portes(i)
        x=w*.5-(2.364 if not i else 2.154)
        for k in (-1,0,1):
            portes.append((f"seuil {i} baie {k}",[(x*k,4.,z+s*5.332),(x*k,4.,z-s*5.332)],
                           1.233 if k else ponts[i].libre,2.104 if k else 3.101))
    seuil=Chemins(portes)
    contacts=[[],[]]
    for nom,contact,f in charger(racine/"jeu"):
        pont.examiner(nom,contact,f)
        seuil.examiner(nom,contact,f)
        if not contact:continue
        for i,z in enumerate((3310.,-3310.)):
            if f[:,:,2].min()<z+46. and f[:,:,2].max()>z-46.:contacts[i].append(f)
    pont.sondes(.179)
    print("Portes libres sur les deux axes et les quatre passages de côté")
    for trajet,i,pts in (("chambre basse",0,plan.ANSE),("pesées",0,plan.LOGE),("vigie",1,plan.CROIX)):
        paquet=np.concatenate(contacts[i])
        route=[ponts[i].passage(*p) for p in pts]
        n=verifier_trajet(paquet,route,rayon=.382,tete=1.96,pas=.106,garde=.035)
        print(f"{trajet} · {np.linalg.norm(np.diff(route,axis=0),axis=1).sum():.2f} m · {n} appuis")
    print(f"{pont.total} triangles en situation")


if __name__=="__main__":
    base=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else RACINE
    disque=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else base/"jeu/monde"
    verifier(base,disque)
