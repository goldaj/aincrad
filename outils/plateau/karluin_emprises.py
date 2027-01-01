"""Coupes locales des bâtiments visitables du 005.

Le tracé suit les appuis, avec toutes les poses issues du même registre
que celui du moteur. Les centres des marches sont pris sur les volées.
"""
from argparse import ArgumentParser
import json
import mmap
from pathlib import Path
import struct
import tempfile

import numpy as np
import shapely as sh
from couture_002 import triangles
from karluin_gabarits import RACINE,transformations
from niveaux_plan import batiment,passages,section,tranches
from karluin_degres import COINS,PALIER,tours
import karluin_vieux_plan as vieux
import karluin_citerne_plan as citerne
import karluin_bains_plan as bains

ART=RACINE/"jeu/art/karluin"
MONDE=RACINE/"jeu/monde"


def lire(cle):
    poses=transformations(cle)
    with (ART/(cle+".glb")).open("rb") as f, mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as glb:
        n=struct.unpack_from("<I",glb,12)[0]
        doc=json.loads(glb[20:20+n])
        for o in doc["nodes"]:
            nom=o["name"]
            if "mesh" not in o or not nom.startswith("Appuis"): continue
            for bloc in triangles(glb,nom,blocs=True):
                if not poses:
                    yield bloc
                    continue
                for axes,p in poses[nom.removeprefix("Appuis")]:
                    yield bloc@axes+p


def salle_meublee(cles,cadre,h,titre,volees=()):
    tri=np.vstack([t for cle in cles for t in lire(cle)])
    sol=passages(tri,h)
    murs=section(tri,h+1.423)
    # Les plateaux des guéridons n'atteignent pas 81 cm. Prendre une
    # troisième coupe à travers leur rebord, au-dessus du pied central.
    bas=sh.union_all([section(tri,h+seuil) for seuil in (.477,.756,.81)])
    formes=[tranches(v,sh.box(*cadre)) for v in (sol,sh.difference(bas,murs,grid_size=.008),murs)]
    if not formes[0] or not formes[2]: raise ValueError(titre)
    return dict(cadre=cadre,coupes=[dict(hauteur=h,titre=titre,formes=formes,escaliers=volees)])


def coupes():
    # La chambre n'englobe pas les piles de la terrasse. Les deux cadres
    # ont la même trémie et sont réunis pour choisir le niveau en marchant.
    marche=[[38.89,43.731,343.511,3793.035,331.24,3793.035,2.685]]
    salle=salle_meublee(["auberge","hotellerie","banquet","couverts","piles","rebord"],
              [301.667,3790.824,347.288,3809.175],38.89,"Blink & Brink   ·   Restaurant",marche)
    chambre=salle_meublee(["auberge","hotellerie","chambre"],[320.677,3790.824,347.288,3809.175],
              43.731,"Blink & Brink   ·   Chambre",marche)
    chambre["coupes"][0]["limites"]=chambre["cadre"]
    salle["coupes"]+=chambre["coupes"]
    niveaux=[salle,salle_meublee(["couronne","patisserie"],[136.86,-89.644,153.16,-73.883],
                              21.78,"Café de la Couronne")]
    retour=[]
    for i in range(4):
        x,z,a,l=(282.193,3165.,3155.,4.397) if i%2 else (287.5,3155.,3165.,4.997)
        retour.append([28.-i*4.,32.-i*4.,x,z,x,a,l])
    niveaux.append(batiment(lire,["tabletiers"],[274.736,3151.08,295.261,3169.36],
              [(16.,"Tabletiers   ·   Passage bas"),(20.,"Tabletiers   ·   Retour III"),
               (24.,"Tabletiers   ·   Retour II"),(28.,"Tabletiers   ·   Retour I"),
               (32.,"Tabletiers   ·   Atelier")],retour))
    # Le premier départ est dans la rue, dont le plan d'ensemble reste
    # actif. Chaque palier supérieur apparie les deux volées qu'il dessert.
    marches=[]
    etages=[]
    for i,a,b,_ in tours():
        marches.append([a[1],b[1],a[0],a[2],b[0],b[2],2.*PALIER])
        titre="Terrasse aux oranges" if i==4 else "Guet   ·   Palier "+str(i+1)
        etages.append((b[1],titre))
    x,z=zip(*COINS)
    niveaux.append(batiment(lire,["guet"],[min(x)-PALIER,min(z)-PALIER,
                             max(x)+PALIER,max(z)+PALIER],etages,marches))
    # La chambre de fonte a des piles qui montent plus haut que les clefs.
    # Leur section ne forme aucun mur au niveau de la galerie voisine.
    descentes=[v.coupe() for v in vieux.DESCENTE+vieux.ROTONDE]
    fonte=batiment(lire,["creuset","clefs"],[1235.,3502.,1279.,3559.],
              [(vieux.CLOCHE,"Château   ·   Fonderie")],descentes)
    clefs=batiment(lire,["clefs","fondeurs"],[1251.,3485.,1291.,3526.],
              [(vieux.CLEFS,"Château   ·   Galerie des clefs")],descentes)
    for etage in (fonte,clefs):
        etage["coupes"][0]["limites"]=etage["cadre"]
    niveaux.append(dict(cadre=[1235.,3485.,1291.,3559.],coupes=fonte["coupes"]+clefs["coupes"]))
    galerie=[(v.fin[1],"Château   ·   "+("Loge du couchant" if v.fin[1]==vieux.LOGE else "Palier "+str(i+1)))
             for i,v in enumerate(vieux.GRANDE)]
    niveaux.append(batiment(lire,["grand_degre"],[1209.,3452.,1247.,3535.],
              galerie,[v.coupe() for v in vieux.GRANDE]))
    # La seconde marche sous l'eau garde le dessin du quai et de la
    # margelle. L'îlot central reste lisible sur les deux vues au sol.
    marches=[v.coupe() for v in citerne.VOLEES]
    bassin=batiment(lire,["regards","piscine"],[-1662.,-3881.,-1598.,-3827.],
                    [(citerne.QUAI,"Citerne   ·   Coursive")],marches)
    eau=dict(bassin["coupes"][0],hauteur=citerne.FOND,titre="Citerne   ·   Bassin")
    eau["escaliers"]=[citerne.IMMERSION[0].coupe()]
    bassin["coupes"].insert(0,eau)
    coude=batiment(lire,["regards","pluvium"],[-1642.,-3881.,-1613.,-3851.],
                   [(citerne.PALIER,"Citerne   ·   Descente")],marches)
    coude["coupes"][0]["limites"]=coude["cadre"]
    bassin["coupes"]+=coude["coupes"]
    niveaux.append(bassin)
    niveaux.append(batiment(lire,["bains","aromates","palmes"],[-773.61,-2700.55,-759.36,-2688.094],
              [(bains.BASSIN,"Shiyaya   ·   Cuve"),(bains.SALLE,"Shiyaya   ·   Salle des bains")],
              [v.coupe() for v in bains.VOLEES]))
    print(sum(len(b["coupes"]) for b in niveaux),"coupes intérieures sur les appuis")
    return (json.dumps(niveaux,ensure_ascii=False,separators=(",",":"),allow_nan=False)+"\n").encode()


def enregistrer(nom,contenu,verifier):
    f=MONDE/nom
    if verifier:
        if contenu!=f.read_bytes(): raise ValueError(f"Régénérer {nom}")
    else:
        with tempfile.TemporaryDirectory(dir=MONDE) as dossier:
            t=Path(dossier)/nom
            t.write_bytes(contenu)
            t.replace(f)
    print(nom,len(contenu),"octets")


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--verifier",action="store_true")
    args=parser.parse_args()
    enregistrer("niveaux_karluin.json",coupes(),args.verifier)
