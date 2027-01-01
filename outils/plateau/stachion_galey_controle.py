"""Audit des passages de Galey sur les banques GLB réellement livrées."""
from math import sin, cos, radians
from pathlib import Path
import json
import sys
import numpy as np
from stachion_place_controle import RACINE, scene_assets, triangles
from stachion_auberge_controle import verifier_trajet, rencontre

ORIGINE=(-2570.,32.12,-3680.)


def cercle(a,r=121.,h=30.):
    return r*sin(radians(a)),h,-r*cos(radians(a))


def trajets():
    tour=[(-40.,0.,61.),(-40.,8.,89.),(-40.,8.,91.),(-35.,8.,91.),(-35.,8.,89.),
          (-35.,16.,61.),(-35.,16.,59.),(-30.,16.,59.),(-30.,16.,61.),(-30.,24.,89.),
          (-30.,24.,96.),(0.,24.,96.),(0.,24.,132.)]
    vol=[(-92.,0.,-14.),(-92.,5.,1.),(-92.,5.,3.2),(-97.,5.,3.2),(-97.,5.,1.),
         (-97.,10.,-14.),(-97.,10.,-17.)]
    return {
        "pont":[(0.,-.12,215.6),(0.,0.,214.),(0.,0.,146.),(0.,-.12,144.4)],
        "porte":[(0.,-.12,120.),(0.,.009,118.),(0.,0.,93.),(0.,0.,17.69)],
        "galerie":[(0.,0.,42.),(-40.,0.,42.)]+tour,
        "promenoir":[(0.,24.,96.),(39.,24.,96.)],
        "ouest":[(0.,0.,38.),(-43.,0.,38.),(-43.,0.,-17.3),(-85.2,0.,-17.3),(-92.,0.,-17.3)]+vol,
        "chambre":[vol[-1],(-103.,10.,-17.),(-103.,10.,16.25),(-111.2,10.,16.25)],
        "terrasse":[vol[-1],(-92.,10.,-17.),(-92.,10.,-14.),(-92.,15.,1.),(-92.,15.,3.2),
                    (-97.,15.,3.2),(-97.,15.,1.),(-97.,20.,-14.),(-97.,20.,-20.5),
                    (-103.5,20.,-20.5),(-103.5,20.,19.),(-108.,20.,19.),(-108.,20.,17.),
                    (-108.,30.,-15.),(-108.,30.,-17.3),(-119.91,30.,-17.3)],
        "event":[(-119.91,30.,-17.3)]+[cercle(a) for a in range(-80,31,5)]
                +[cercle(30,112.),cercle(35,112.),cercle(35,116.*cos(radians(2.5))),
                  cercle(35,125.973,26.9),cercle(35,126.729,26.9)],
        "vigie":[cercle(35,112.),cercle(40,112.)]+[cercle(a) for a in range(40,151,5)],
        "bains":[(-85.2,0.,-17.3),(-85.2,0.,-13.),(-85.2,-9.,14.),(-85.2,-9.,16.5),(-71.,-9.,16.5)],
        "festin":[(0.,0.,38.),(31.,0.,38.),(31.,0.,-52.),(0.,0.,-52.),(0.,0.,-89.),
                  (-10.,0.,-89.),(-10.,0.,-91.5),(-7.5,0.,-91.5),(7.5,5.,-91.5),
                  (11.,5.,-91.5),(11.,5.,-94.5),(0.,5.,-94.5)],
    }


def verifier_sol(dossier,appuis):
    """Le profil relu est le sol triangulé, y compris au fond du ravin."""
    from relief_jeu import Relief
    plan=json.loads((dossier/"stachion.json").read_text(encoding="utf-8-sig"))
    relief=Relief.depuis_disque(dossier/"stachion.bin",plan)
    def hauteur(x,z):
        return relief.hauteur(ORIGINE[0]+x,ORIGINE[2]+z)-ORIGINE[1]
    n=0
    for nom,ligne in trajets().items():
        for a,b in zip(ligne,ligne[1:]):
            a,b=np.array(a),np.array(b)
            dx,_,dz=b-a
            l=np.hypot(dx,dz)
            for x,h,z in np.linspace(a,b,int(np.ceil(l/.183))+1):
                for v in (-.31,0.,.31):
                    assert hauteur(x+v*dz/l,z-v*dx/l)<h+.016,(nom,x,z,"terrain trop haut")
                    n+=1
    # Raccord de la porte et deux rives du pont. Sous le plancher des
    # bains, le sol naturel ne remonte jamais dans l'eau ni dans la salle.
    for z,borne in ((120.,-4.1),(144.4,-4.54),(215.6,-9.6)):
        for x in np.linspace(borne,4.1,42):
            assert abs(hauteur(x,z)+.12)<.013,(x,z,"raccord")
    for x in range(-88,-52):
        for z in range(5,28):
            assert hauteur(x,z)<-9.83,(x,z,"bain")
    # Entre les deux modèles, le sol de jeu porte toute la marche.
    for a,b in ((120.,144.4),(215.6,224.)):
        for z in np.linspace(a,b,144):
            assert all(abs(hauteur(x,z)+.12)<.013 for x in (-.31,0.,.31))
        assert not rencontre(appuis,np.array([-.31,.02,a]),np.array([.31,1.79,b]))
    denivele=-hauteur(0.,180.)
    assert denivele>19.
    return n,round(denivele,2)


def verifier(export,dossier=None):
    sys.path.insert(0,str(RACINE/"outils/horunka"))
    from source_blender import verifier_source
    if not verifier_source(export/"sources/plateau/GaleyStachion.blend"):
        raise ValueError("Contrôle des métadonnées Blender")
    art=export/"jeu/art/stachion"
    doc=json.loads((export/"jeu/monde/quartiers_stachion.json").read_text(encoding="utf-8"))
    lots=doc["chantiers"]["GaleyStachion"]["lots"]
    audit=scene_assets.audit(art,{"schema":"scene-3d/1","glb":[k+".glb" for k in lots],
        "attributes":["POSITION","NORMAL","TEXCOORD_0","TEXCOORD_1","COLOR_0"]})
    objets={nom:f for k in lots for nom,f in triangles(art/(k+".glb"),ORIGINE)}
    appuis=np.concatenate([f for nom,f in objets.items() if nom.startswith("Appuis")])
    visibles=np.concatenate([f for nom,f in objets.items() if not nom.startswith("Appuis")])
    n=0
    erreurs=[]
    for faces,garde in ((appuis,.016),(visibles,.116)):
        bas,haut=faces.min(axis=1),faces.max(axis=1)
        for nom,points in trajets().items():
            for a,b in zip(points,points[1:]):
                mask=((bas<=np.maximum(a,b)+[.91,2.4,.91]) & (haut>=np.minimum(a,b)-.91)).all(axis=1)
                f=faces[mask]
                try:
                    for chemin in ([a,b],[b,a]):
                        n+=verifier_trajet(f,chemin,garde=garde)
                except AssertionError as e:
                    erreurs.append((nom,garde,str(e)))
                    break
    if erreurs:
        raise AssertionError(erreurs)
    # Dégagement entre les meneaux et le plateau sur la ligne de vue ouest.
    assert not rencontre(appuis,np.array([-142.,11.322,16.14]),np.array([-113.56,11.816,16.37]))
    sondes,chute=verifier_sol(dossier or export/"jeu/monde",appuis)
    print(sondes,"points sur sol triangulé, écart tablier-fond",chute,"m")
    print(len(lots),"banques",len(objets),"maillages",len(appuis),"triangles d'appui",
          len(visibles),"visibles",n,"contrôles aller-retour",str(audit)[:96])


if __name__=="__main__":
    verifier(Path(sys.argv[1]) if len(sys.argv)>1 else RACINE,
             Path(sys.argv[2]) if len(sys.argv)>2 else None)
