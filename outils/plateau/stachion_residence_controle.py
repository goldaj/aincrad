"""Résidence du 006. Vérifier les détours et la montée jusqu'aux vantaux.

python -B outils/plateau/stachion_residence_controle.py [racine exportée]
"""
from pathlib import Path
import csv
import json
import sys
import zlib

import numpy as np
from shapely import LineString, box

from degagements_quartiers import instances, empreintes, degagements, profil

RACINE = Path(__file__).resolve().parents[2]


def palier(monde):
    # Lire les triangles du vrai terrain avec une marge autour des jardins.
    carte = json.loads((monde/"stachion.json").read_text(encoding="utf-8"))
    n0 = 0
    with (monde/"stachion.bin").open("rb") as f:
        for index, valeur in carte["secteurs"].items():
            j, i = divmod(int(index), carte["cote"])
            pas = carte["taille"]
            x, z = (np.array([i,j])-carte["cote"]*.5)*pas
            if x>2246 or x+pas<2154 or z>-2617 or z+pas<-2708:
                continue
            adresse, taille, _, n, ni = valeur[:5]
            f.seek(adresse)
            b = zlib.decompress(f.read(taille))
            sommets = np.frombuffer(b,"<f4",n*3).reshape(-1,3)
            idx = np.frombuffer(b,"<i4",ni,20*n).reshape(-1,3)
            tri = sommets[idx]
            lo, hi = tri.min(axis=1), tri.max(axis=1)
            choisis = tri[(lo[:,0]<=2246)&(hi[:,0]>=2154)&(lo[:,2]<=-2617)&(hi[:,2]>=-2708)]
            n0 += len(choisis)
            if np.any(choisis[:,:,1]!=24.):
                raise ValueError("Revoir les terrasses de la résidence")
    if not n0:
        raise ValueError("Terrain absent")
    return n0


def verifier(export=RACINE, racine=RACINE):
    src = racine/"docs/cartes/006-v1/donnees"
    terrain = palier(racine/"jeu/monde")
    volumes = {True: [], False: []}
    for _, contact, tri in instances(export/"jeu", "stachion", "ResidenceStachion"):
        volumes[contact].append(tri)
    appuis, vues = (np.concatenate(volumes[k]) for k in (True,False))
    emprise = box(*vues[:,:,::2].min(axis=(0,1)), *vues[:,:,::2].max(axis=(0,1)))
    proches = []
    with (src/"implantations.csv").open(encoding="utf-8-sig",newline="") as f:
        for r in csv.DictReader(f):
            x,z = float(r["x_est_m"]),float(r["y_sud_m"])
            a,b = float(r["largeur_m"])*.5,float(r["profondeur_m"])*.5
            if float(r["angle_horaire_deg"])%180:
                a,b = b,a
            proches.append(emprise.distance(box(x-a,z-b,x+a,z+b)))
    if min(proches)<=0:
        raise ValueError("Parcelle voisine recouverte")
    traces = json.loads((src/"traces.json").read_text(encoding="utf-8-sig"))
    voies = [(k+str(j), r["trace"], r["largeur"]*.5) for k in ("rues","voies")
             for j,r in enumerate(traces[k]) if LineString(r["trace"]).distance(emprise)<10.]
    if not {"rues14","voies7"}.issubset({nom for nom,_,_ in voies}):
        raise ValueError("Les accès nord de la carte ont changé")
    voies.append(("cour",[(2200,-2661),(2200,-2697.92),(2175,-2697.92),
                            (2175,-2696.75),(2169,-2696.75),(2169,-2700.1)],.65))
    for x,s in ((2180,-1),(2220,1)):
        z = np.linspace(-2663.87,-2674.21,260)
        y = profil(appuis,zip(np.full(len(z),x),z),24.,27.45)
        prevu = 24.+np.clip((-2664.32-z)/7.68,0.,1.)*3.2
        if abs(y-prevu).max()>.027 or abs(np.diff(y)).max()>.025:
            raise ValueError(f"Volée ou palier interrompu à x = {x}")
        a = 2200+31.53*s
        voies.append((f"berceau {x}",[(2200,-2620),(x,-2620),(x,-2639),(2200+27*s,-2639),
                                    (2200+27*s,-2641.2),(a,-2641.2),(a,-2645)],.65))
    print(terrain,"triangles de terrain à 24 m. Deux volées de 3,20 m. Voisin à",round(min(proches),3),"m")
    for nom, tri in (("appuis",appuis),("visuel",vues)):
        print(nom,degagements(empreintes(tri,24.),voies))


if __name__=="__main__":
    verifier(*map(Path,sys.argv[1:]))
