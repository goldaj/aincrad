"""Dessiner les ouvrages physiques du 004 aux deux échelles du jeu.

La carte d'étude reste indépendante. Les grandes emprises sont tirées des
contacts de l'export, les rives du souterrain des sections de sa voûte.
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
from contours_plan import Contours
from niveaux_plan import coupes, section

RACINE=Path(__file__).resolve().parents[2]
ART=RACINE/"jeu/art/rovia"
MONDE=RACINE/"jeu/monde"
# Les deux classes distinguent la silhouette d'un logis du tablier voisin.
# L'altitude ici est une convention de lecture, pas une cote de l'œuvre.
MURS={"Yofel":23., "Usco":4.3, "Pavillon":6., "Transfert004":5.6,
      "Chantier004":5.7, "Calfat004":6.49, "Cadran004":7.76, "Rues004":7., "Parvis004":14., "Oratoire004":24.,
      "Marees004":10., "Fort004":27., "Vannes004":31., "Village004":30., "Viviers004":4.2,"Voiles004":23.56}
BASE,TOIT,PIERRE,EAU,CRISTAL,RUE=range(6)


def lire_triangles(cle):
    with (ART/(cle+".glb")).open("rb") as f, mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as glb:
        n=struct.unpack_from("<I",glb,12)[0]
        doc=json.loads(glb[20:20+n])
        for o in doc["nodes"]:
            if o["name"].startswith("Appuis"):
                yield from triangles(glb,o["name"],blocs=True)


def polygones(s):
    if s.is_empty: return
    if s.geom_type=="Polygon":
        yield s
    elif s.geom_type in ("MultiPolygon","GeometryCollection"):
        for p in s.geoms:
            yield from polygones(p)


def reduire(polys,seuil=.42,pas=.04):
    if not len(polys): return []
    forme=sh.union_all(polys,grid_size=pas)
    forme=sh.simplify(forme,.091,preserve_topology=True)
    resultat=[]
    for p in polygones(forme):
        if p.area<seuil: continue
        def coord(anneau):
            a=sh.get_coordinates(anneau).round(3)
            return a.ravel().tolist()
        resultat.append([coord(p.exterior),*(coord(i) for i in p.interiors
                                              if sh.Polygon(i).area>seuil)])
    return resultat


def projection(nom,cle,lots):
    if not lots: return []
    tri=np.vstack(lots).astype(np.float64)
    normale=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
    aire=abs(normale[:,1])
    y=tri[:,:,1].mean(axis=1)
    if cle.startswith("allees_"):
        # Les rues sont jointives sur plusieurs centaines de mètres.
        # Découper avant de les indexer pour la mini-carte et les herbiers.
        forme=sh.union_all(sh.polygons(tri[aire>.00001][:,:,[0,2]]),grid_size=.003)
        x,z,x1,z1=forme.bounds
        ix,iz=np.mgrid[int(x//12):int(x1//12)+1,int(z//12):int(z1//12)+1]*12
        cases=sh.box(ix,iz,ix+12,iz+12).ravel()
        dessins=[]
        for morceaux in sh.intersection(cases,forme):
            for polygone in reduire(list(polygones(morceaux)),.039,.012):
                dessins.append([RUE,polygone])
        return dessins
    if nom=="Berceau004":
        # Distinguer les piles et le passage navigable. La projection
        # verticale du toit donnerait ici un barrage d'une rive à l'autre.
        obstacles=section(tri,1.121)
        return [[PIERRE,anneau] for anneau in reduire(list(polygones(obstacles)),.418)]
    if nom=="Conduit004":
        # Ni la voûte ni l'eau ne sont des jetées. Conserver les socles qui
        # coupent le plan du canal. Les pointes portent souvent peu de faces.
        bas=tri[:,:,1].min(axis=1)
        haut=tri[:,:,1].max(axis=1)
        ok=(bas<.98)&(haut>1.02)&(aire>.018)&(haut<9.)
        classes=[(CRISTAL,ok,1.04)]
    else:
        ok=(aire>.062)&(aire>=np.linalg.norm(normale,axis=1)*.84)&(y>1.071)
        toit=y>MURS.get(nom,120.)
        classes=[(BASE,ok&~toit,.646),(TOIT,ok&toit,1.02)]
    dessins=[]
    for couleur,filtre,seuil in classes:
        t=tri[filtre][:,:,[0,2]]
        if not len(t): continue
        for polygone in reduire(sh.polygons(t),seuil):
            dessins.append([couleur,polygone])
    return dessins


def verifier_dessertes(adresses,cles,altitude,marge=.418):
    """Réserver au piéton le pied de chaque porte, y compris les fermées.

    Contrôle plan conservateur des contacts à hauteur de hanche et de tête.
    La marche dans le moteur reste nécessaire pour les seuils et les pentes.
    """
    from math import cos,sin
    obstacles=[]
    for cle in cles:
        for t in lire_triangles(cle):
            ok=(t[:,:,1].min(axis=1)<altitude+1.846)&(t[:,:,1].max(axis=1)>altitude+.247)
            if ok.any():obstacles.extend(sh.linestrings(t[ok][:,:,[0,2]][:,[0,1,2,0]]))
    if not obstacles:raise ValueError("Aucun contact à ces adresses")
    arbre=sh.STRtree(obstacles)
    echec=[]
    for i,(_,x,z,w,l,a) in adresses.items():
        def q(r):
            return x-(l*.5+r)*sin(a),z+(l*.5+r)*cos(a)
        voie=sh.LineString([q(.699),q(3.627)])
        if len(arbre.query(voie,predicate="dwithin",distance=marge)):
            echec.append(i)
    if echec:raise ValueError(f"Accès à pied obstrué devant les logis {echec}")
    print(len(adresses),"pieds de portes vérifiés sur les contacts exportés")


def produire(cache=None):
    contours=Contours(cache,__file__)
    doc=json.loads((MONDE/"quartiers_rovia.json").read_text(encoding="utf-8"))
    plan=json.loads((MONDE/"rovia.json").read_text(encoding="utf-8"))
    adresses={i:b for i,b in enumerate(plan["batiments"])
              if 411<=i<=481 and b[0] in ("toit","grenier")}
    if len(adresses)!=63:raise ValueError("Vérifier les adresses du village de l’ouest")
    zones=("Village004","Verre004","Souffleurs004")
    verifier_dessertes(adresses,[cle for k in zones for cle in doc["chantiers"][k]["lots"]
                                if not cle.startswith("allees_")],20.522)
    import rovia_voiles_plan as sud
    maisons={i:plan["batiments"][i] for i in sud.MAISONS}
    if len(maisons)!=26:raise ValueError("Vérifier les adresses du dernier village")
    verifier_dessertes(maisons,[cle for k in ("Voiles004","Toilerie004","Ouvrages004")
                               for cle in doc["chantiers"][k]["lots"]
                               if not cle.startswith("allees_")],sud.DALLES)
    resultat=[]
    for nom,fiche in sorted(doc["chantiers"].items()):
        # Les contours des îlots et les façades des îles de Rovia sont déjà
        # lus sur le plan de la ville. Garder les petits quais ajoutés à part.
        for cle,rectangle in sorted(fiche["lots"].items()):
            if cle.startswith("rovia_"): continue
            dessins=contours.projeter(nom,cle,list(lire_triangles(cle)),projection)
            if dessins:
                resultat.append([nom in ("Conduit004","Marees004"),rectangle,dessins])
    for cle,sections in doc["chantiers"]["Conduit004"].get("coupes",{}).items():
        bande=[[i[0:2],i[2:4],j[2:4],j[0:2]] for i,j in zip(sections,sections[1:])]
        figures=reduire(sh.polygons(np.array(bande)),.086,.01)
        if not figures: raise ValueError(f"Chenal sans largeur · {cle}")
        resultat.insert(0,[True,doc["chantiers"]["Conduit004"]["lots"][cle],
                            [[EAU,p] for p in figures]])
    if cache:
        print(f"Contours · {contours.lus} repris · {contours.calcules} recalculés")
    print(len(resultat),"lots sur le plan,",sum(len(f[2]) for f in resultat),"emprises")
    return (json.dumps(resultat,separators=(",",":"))+"\n").encode()


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument("--verifier",action="store_true")
    mode.add_argument("--cache",type=Path,help="Reprendre les contours dont les triangles et la méthode sont inchangés")
    args=parser.parse_args()
    sorties={"emprises_rovia.json":produire(args.cache),
             "niveaux_rovia.json":coupes(lire_triangles,json.loads((MONDE/"rovia.json").read_text(encoding="utf-8")))}
    for nom,octets in sorties.items():
        cible=MONDE/nom
        if args.verifier:
            if octets!=cible.read_bytes(): raise ValueError(f"Régénérer {nom}")
        else:
            with tempfile.TemporaryDirectory(dir=MONDE) as dossier:
                f=Path(dossier)/nom
                f.write_bytes(octets)
                f.replace(cible)
