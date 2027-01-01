"""Contrôles des sept voies et des quatre découvertes d'Aralo, GLB posés."""
import json
from pathlib import Path
import sys

import numpy as np
from shapely import convex_hull, multipoints, LineString, Point

from degagements_quartiers import instances, degagements, profil
from stachion_auberge_controle import verifier_trajet
from stachion_place_controle import RACINE, scene_assets
from surfaces import surfaces, verifier_surfaces
from relief_jeu import Relief


def verifier(racine,export):
    jeu=export/"jeu"
    dossier=jeu/"art/stachion"
    doc=json.loads((jeu/"monde/quartiers_stachion.json").read_text(encoding="utf-8"))
    fiche=doc["chantiers"]["AraloStachion"]
    plan=json.loads((racine/"docs/cartes/006-v1/donnees/traces.json").read_text(encoding="utf-8-sig"))
    liste=sorted(set(fiche["lots"])|set(fiche["instances"]))
    scene_assets.audit(dossier,{"schema":"scene-3d/1","glb":[cle+".glb" for cle in liste],
                        "attributes":["POSITION","NORMAL","TEXCOORD_0","TEXCOORD_1","COLOR_0"]})
    sol=Relief(racine,"stachion")
    obstacles=[[],[]]
    accotements=[]
    appuis={}
    def traiter(nom,contact,f,unique=False):
        if contact and nom in ("TeinturieAralo","FoursAralo","SiloDuVent","HorlogeDEau"):
            appuis[nom]=f
        # Au-delà du palier la pente varie. Contrôler alors toute la
        # projection des bornes, pierres et végétaux jusqu'aux raccords.
        if unique or nom in ("CheminsAralo","ProcheGaletsAralo"):
            pts=f[:,:,::2]
            rayon=np.linalg.norm(pts-[-1460.,-2670.],axis=2)
            if unique and rayon.max()>109.:
                accotements.append(convex_hull(multipoints(pts.reshape(-1,2))))
            elif not unique:
                accotements.extend(convex_hull(multipoints(pts[rayon.max(axis=1)>110.])))
        t=f[(f[:,:,1].min(axis=1)<17.31)&(f[:,:,1].max(axis=1)>15.094),:,::2]
        if not len(t):
            return
        if unique:
            obstacles[contact].append(convex_hull(multipoints(t.reshape(-1,2))))
        else:
            obstacles[contact].extend(convex_hull(multipoints(t)))
    for cle in fiche["lots"]:
        fichier=dossier/(cle+".glb")
        verifier_surfaces(fichier)
        for nom,pts,idx,_ in surfaces(fichier):
            traiter(nom,nom.startswith("Appuis"),pts[idx])
    for nom,contact,f in instances(jeu,"stachion","AraloStachion"):
        traiter(nom,contact,f,True)
    chemins=[]
    disque=Point(-1460.,-2670.).buffer(109.)
    for k,index in (("rues",range(56,61)),("voies",(2,11))):
        for i in index:
            ligne=plan[k][i]
            axe=LineString(ligne["trace"]).intersection(disque)
            chemins.append((f"{k} {i}",list(axe.coords),ligne["largeur"]*.5))
            for x,z in axe.coords:
                assert abs(sol.hauteur(x,z)-15.)<.047,(k,i,x,z)
    for i,nom in enumerate(("aspect","contact")):
        print(nom,degagements(np.array(obstacles[i]),chemins))
    bords=[(f"voie {k}",plan["voies"][k]["trace"],3.) for k in (2,11)]
    print("Accotements",degagements(np.array(accotements),bords))
    controles=0
    for familles in fiche["instances"]["aralo_maisons"].values():
        for nom,portees in familles.items():
            if nom not in appuis:
                continue
            x,y,z,a,l,h,e=next(iter(portees.values()))
            def pose(u,v,t):
                return np.array([x+l*u*np.cos(a)-e*t*np.sin(a),y+v*h,z+l*u*np.sin(a)+e*t*np.cos(a)])
            if nom=="SiloDuVent":
                route=[pose(-5.291,0.,-4.137),pose(4.112,3.5825,-4.137),
                       pose(4.663,3.5825,-4.137),pose(4.663,3.5825,4.018),pose(2.777,3.5825,4.018)]
                controles+=verifier_trajet(appuis[nom],route,rayon=.308,tete=1.94,pas=.09)
            else:
                h0=.0375 if nom=="HorlogeDEau" else .03
                route=[pose(0.,h0,t) for t in (4.39,-4.39)]
                controles+=verifier_trajet(appuis[nom],route,rayon=.74,tete=2.1,pas=.09)
                if nom=="HorlogeDEau":
                    axe=np.array([pose(u,h0,0.)[::2] for u in (-2.,0.,2.)])
                    assert np.max(abs(profil(appuis[nom],axe,14.9,15.2)-15.0375))<.003
    assert len(appuis)==4
    print("Traversées et grenier",controles,"prises d'appui")


if __name__=="__main__":
    base=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else RACINE
    verifier(base,Path(sys.argv[2]).resolve() if len(sys.argv)>2 else base)
