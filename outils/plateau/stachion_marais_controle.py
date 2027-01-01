"""Essais de marche et de peuplement du marais à partir des exports réels."""
from pathlib import Path
import json
import struct
import sys
import zlib

import numpy as np
from shapely import convex_hull,multipoints
from scipy.spatial import cKDTree

from degagements_quartiers import instances,degagements,profil
from stachion_auberge_controle import verifier_trajet
from stachion_place_controle import RACINE,scene_assets
from stachion_marais_plan import SITES,position
from stachion_marais_semis import ouvrages,distances
from relief_jeu import Relief
from secteurs_plan import decouper
from surfaces import surfaces,verifier_surfaces


BIFURCATIONS={
    "Herons":[[(0.,-8.),(0.,-.43),(0.,5.73),(-6.5,6.732),(-6.5,8.)],
              [(0.,5.73),(6.5,6.732),(6.5,8.)]],
    "Carrelet":[[(7.6,0.),(18.,0.)],[(63.,0.),(70.,0.),(70.,7.5)]],
    "Nasse":[[(0.,-5.7),(0.,5.7)],[(0.,0.),(-3.16,0.)]],
    "Vannerie":[[(56.,0.),(63.3,0.),(68.436,0.)]],
}


def monde(rep,trace):
    return np.array([(position(rep,a,b)[0],y,position(rep,a,b)[1]) for a,y,b in trace])


def ouvrage(nom,appuis,sol):
    rep,terrasses,chemins,rampes=SITES[nom]
    prises=0
    for i,(l,trace) in enumerate(chemins):
        chemin=monde(rep,trace)
        rayon=min(l*.318,.72)
        prises+=verifier_trajet(appuis,chemin,rayon=rayon,tete=1.94,pas=.096)
        # Contrôler l'affleurement et les débouchés sur le vrai relief.
        for a,b in zip(chemin,chemin[1:]):
            axe=(b-a)[::2]
            n=np.linalg.norm(axe)
            u=axe[::-1]*[-1,1]/n
            valeurs=[]
            for x,y,z in np.linspace(a,b,int(n/.271)+2):
                valeurs.append([sol.hauteur(x+r*u[0],z+r*u[1])-y for r in (-rayon,0.,rayon)])
            if i in rampes:
                v=np.array(valeurs)
                assert (v[0]*v[-1]<0).all(),(nom,i,v[[0,-1]])
            else:
                assert np.max(valeurs)<0.,(nom,i)
    for ligne in BIFURCATIONS[nom]:
        x,z=ligne[0]
        y=next(y for a,b,d,e,y in terrasses if a<=x<=b and d<=z<=e)
        chemin=monde(rep,[(a,y,b) for a,b in ligne])
        prises+=verifier_trajet(appuis,chemin,rayon=.371,tete=1.94,pas=.089)
    return prises


def plantes(sol,fichier,dossier):
    """Lire le flux de poses du semis, y compris les poses remises à l'intégrateur."""
    if not fichier.is_file():
        raise FileNotFoundError(fichier)
    etude=json.loads(Path(__file__).with_name("stachion_marais.json").read_text(encoding="utf-8"))
    plante=etude["sujets"]
    modeles={nom:pts for nom,pts,*_ in surfaces(dossier/(etude["banque"]+".glb"))}
    for nom,modele in plante.items():
        assert nom in modeles and set(modele["modeles"])<=modeles.keys()
        if modele.get("contact"):
            assert modele["contact"] in modeles
    plantees=[]
    with fichier.open("rb") as f:
        marque,pas,n=struct.unpack("<4sII",f.read(12))
        assert marque==b"RP01" and pas==76
        index=json.loads(f.read(n))
        for adresse,taille,brut in index.values():
            f.seek(12+n+adresse)
            b=zlib.decompress(f.read(taille))
            assert len(b)==brut
            cellule=json.loads(b).get(etude["banque"],{})
            for nom,poses in cellule.items():
                if nom not in plante:continue
                mode=plante[nom]
                lignes=next(iter(poses.values()))
                for m,d in zip(mode["modeles"],mode["portees"],strict=True):
                    assert cellule[m][str(d)]==lignes
                a=np.asarray(lignes).reshape(-1,7)
                lot=nom.startswith("Lotus")
                repere=1 if lot else 2 if mode.get("contact") else 0
                plantees.append(np.column_stack([a[:,:3],a[:,4]*mode["rayon"],np.full(len(a),repere)]))
    q=np.vstack(plantees)
    assert np.isfinite(q).all() and len(q)>15000
    positions=q[:,[0,2]]
    garde=distances(positions,ouvrages(sol.plan["voies"]))-q[:,3]
    assert garde.min()>-.004,garde.min()
    for i in (4,15):
        voie=np.array(sol.plan["voies"][i])
        axe=decouper(voie,.31)
        marge=cKDTree(axe).query(positions)[0]-sol.plan["largeurs"][i]*.5-q[:,3]
        assert marge.min()>.331,(i,marge.min())
        pts=decouper(voie[10:-10] if i==4 else voie,.89)
        loin=cKDTree(positions).query(pts)[0].max()
        assert loin<18.,(i,loin)
        print("Voie",i,"marge végétale en m",round(float(marge.min()),3),
              "distance maximale au premier pied",round(float(loin),2))
    sol_eau=sol.plan["niveau_eau"]
    flottants=q[:,4]==1
    assert flottants.sum()>80 and np.max(np.abs(q[flottants,1]-sol_eau))<.0002
    for i,(x,y,z,rayon,repere) in enumerate(q[::97]):
        h=sol.hauteur(x,z)
        if repere==1:
            assert h<sol_eau-.2
        else:
            assert -.001<h-y<.259,(x,y,z,h)
    for x,y,z,r,_ in q[flottants][::27]:
        for a in range(8):
            assert sol.hauteur(x+r*np.cos(a*.7854),z+r*np.sin(a*.7854))<sol_eau
    print(len(q),"sujets liés dont",int((q[:,4]==2).sum()),"contacts et",
          int(flottants.sum()),"flottants")


def verifier(dest,relief,semis):
    jeu=dest/"jeu"
    dossier=jeu/"art/stachion"
    doc=json.loads((jeu/"monde/quartiers_stachion.json").read_text(encoding="utf-8"))
    fiche=doc["chantiers"]["MaraisStachion"]
    liste=sorted(set(fiche["lots"])|set(fiche["instances"])|set(fiche["appuis"]))
    scene_assets.audit(dossier,{"schema":"scene-3d/1","glb":[cle+".glb" for cle in liste],
                        "attributes":["POSITION","NORMAL","TEXCOORD_0","TEXCOORD_1","COLOR_0"]})
    sol=Relief.depuis_disque(relief/"stachion.bin",json.loads((relief/"stachion.json").read_text(encoding="utf-8")))
    appuis={}
    for cle in liste:
        fichier=dossier/(cle+".glb")
        verifier_surfaces(fichier)
        for nom,pts,idx,_ in surfaces(fichier):
            if nom.startswith("AppuisDigue"):appuis[nom[11:]]=pts[idx]
    for nom in SITES:
        print(nom,ouvrage(nom,appuis[nom],sol),"appuis")
    marge=[]
    for nom,contact,f in instances(jeu,"stachion","MaraisStachion"):
        marge.append(convex_hull(multipoints(f[:,:,::2].reshape(-1,2))))
    voies=sol.plan["voies"]
    chemins=[(str(i),voies[i],l) for i,l in ((4,2.5),(15,1.5))]
    print("Marge des haltes",degagements(np.array(marge),chemins))
    for nom,i,s in (("Nasse",4,slice(55,69)),("Herons",15,slice(97,None))):
        q=decouper(voies[i][s],.226)
        sol_nu=[sol.hauteur(x,z) for x,z in q]
        # Sous l'abri des hérons, retenir le palier et écarter les deux pans du toit.
        tablier=profil(appuis[nom],q,-60.,12.)
        if nom=="Herons":
            abri=np.linalg.norm(q-np.asarray(voies[i][-1]),axis=1)<12.
            tablier[abri]=profil(appuis[nom],q[abri],-60.,4.1)
        hauteur=np.maximum(sol_nu,tablier)
        pente=np.max(abs(np.diff(hauteur))/np.linalg.norm(np.diff(q,axis=0),axis=1))
        assert pente<.42,(nom,pente)
        assert np.min(hauteur)>sol.plan["niveau_eau"]
        print("Voie",i,"pente maximale au droit de la passerelle",round(float(pente),3))
    plantes(sol,semis,dossier)


if __name__=="__main__":
    d=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else RACINE
    chemin=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else d/"jeu/monde"
    dispersion=Path(sys.argv[3]).resolve() if len(sys.argv)>3 else chemin/"lisiere_stachion.bin"
    verifier(d,chemin,dispersion)
