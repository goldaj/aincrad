"""Suribus. Vérifier les 28 rues sur le terrain, les 31 axes et le restaurant.

python -B outils/plateau/stachion_suribus_controle.py [racine exportée]
"""
from pathlib import Path
import json
import csv
import sys
import zlib

import numpy as np
from shapely import LineString, Polygon, STRtree, box, polygons, distance
from shapely import convex_hull, multipoints
from degagements_quartiers import instances, degagements, profil

RACINE = Path(__file__).resolve().parents[2]


def sol(jeu):
    """Triangles dont au moins un sommet s’écarte de plus de 2 mm du palier."""
    monde = jeu/"monde"
    carte = json.loads((monde/"stachion.json").read_text(encoding="utf-8"))
    triangles = []
    total = 0
    with (monde/"stachion.bin").open("rb") as f:
        for index, valeur in carte["secteurs"].items():
            j, i = divmod(int(index), carte["cote"])
            pas = carte["taille"]
            x, z = (np.array([i,j])-carte["cote"]*.5)*pas
            if x>964 or x+pas<506 or z>-2491 or z+pas<-2949:
                continue
            adresse, taille, _, n, ni = valeur[:5]
            f.seek(adresse)
            b = zlib.decompress(f.read(taille))
            sommets = np.frombuffer(b,"<f4",n*3).reshape(-1,3)
            idx = np.frombuffer(b,"<i4",ni,20*n).reshape(-1,3)
            tri = sommets[idx]
            lo,hi = tri.min(axis=1),tri.max(axis=1)
            tri = tri[(lo[:,0]<=964)&(hi[:,0]>=506)&(lo[:,2]<=-2491)&(hi[:,2]>=-2949)]
            total += len(tri)
            triangles.append(tri[(np.abs(tri[:,:,1]-2.2)>.002).any(axis=1)])
    if not total:
        raise ValueError("Aucun triangle du relief de Suribus")
    print(total,"triangles de terrain évalués")
    triangles = np.concatenate(triangles)
    return STRtree(polygons(triangles[:,:,::2]))


def verifier(export=RACINE,racine=RACINE):
    src = racine/"docs/cartes/006-v1/donnees"
    tr = json.loads((src/"traces.json").read_text(encoding="utf-8-sig"))
    rive = LineString(tr["rivieres"][0][1])
    axes = [(f"{k}{i}",r["trace"],r["largeur"]*.5)
            for k,plage in (("rues",range(28,56)),("voies",(0,10)),("ponts",(0,)))
            for i in plage for r in [tr[k][i]]]
    terrain = sol(racine/"jeu")
    franges = []
    for nom,t,r in axes[:28]:
        l = LineString(t).buffer(r)
        if len(terrain.query(l,predicate="intersects")):
            franges.append(nom)
            if len(terrain.query(l.difference(rive.buffer(15.)),predicate="intersects")):
                raise ValueError(f"{nom} · décrochement de rue hors des quais")
    print("Sur les 28 rues, talus uniquement aux franchissements et aux quais",franges)
    pres = []
    with (src/"implantations.csv").open(encoding="utf-8-sig") as f:
        for i,r in enumerate(csv.DictReader(f)):
            x,z = float(r["x_est_m"]),float(r["y_sud_m"])
            if (x-735)**2+(z+2720)**2>216**2:
                continue
            a = np.radians(float(r["angle_horaire_deg"]))
            u = np.array([np.cos(a),np.sin(a)])*float(r["largeur_m"])/2
            v = np.array([-np.sin(a),np.cos(a)])*float(r["profondeur_m"])/2
            if i==393:
                rotation = np.array([[-np.cos(a),-np.sin(a)],[np.sin(a),-np.cos(a)]])
                echelle = np.array([(float(r["largeur_m"])-.77)/12,(float(r["profondeur_m"])-.96)/13])
                centre = np.array([x,z])
            emprise = Polygon(np.array([u+v,u-v,-u-v,-u+v])+[x,z])
            if len(terrain.query(emprise,predicate="intersects")):
                raise ValueError(f"{i} · appui parcellaire hors palier")
            pres.append(i)
    print(len(pres),"implantations à 2,20 m")
    if len(pres)!=171:
        raise ValueError("Édition du plan de Suribus modifiée")
    # Enveloppes convexes par instance à hauteur de marche et au gabarit complet.
    au_sol = {False: [], True: []}
    table = []
    contours = []
    def enveloppe(triangles):
        return convex_hull(multipoints(triangles[...,::2].reshape(-1,2)))

    for nom,contact,t in instances(export/"jeu","stachion","SuribusStachion"):
        lo = t[:,:,1].min(axis=1)
        hi = t[:,:,1].max(axis=1)
        if nom=="TableHaute" and contact:
            table.append(t)
        contours.append(enveloppe(t))
        gabarit = t[(lo<4.85)&(hi>2.282)]
        if len(gabarit):
            au_sol[contact].append(enveloppe(gabarit))
    reserve = min(distance(rive,contours))
    print("Bord du bâti à",round(reserve,3),"m de l'axe du cours d'eau")
    if reserve<15. or min(distance(box(791,-2889.52,819,-2870.48),contours))<=0:
        raise ValueError("Empiètement sur les ouvrages voisins")
    for contact in (True,False):
        marges = degagements(au_sol[contact],axes)
        print("Appuis" if contact else "Visuel",len(marges),"axes, marge",min(marges.values()))
    # Les appuis de la double volée du restaurant sont éprouvés sans moteur.
    appuis = np.concatenate(table)
    for i in range(2):
        t = np.linspace(.001,.999,188)
        qa = np.column_stack((np.full(len(t),-4.9+1.853*i),4.4-6.9*(t if i==0 else 1.-t)))
        y = profil(appuis,qa*echelle@rotation+centre,2.2,9.34)
        ecart = np.max(np.abs(y-(2.2+3.56*(t+i))))
        if ecart>.01:
            raise ValueError(f"Restaurant · volée {i+1}, écart {ecart:.3f} m")
    # La présence d'un plancher ne garantit pas la liberté des trois paliers.
    points = ((0.,[(-4.90,7.92),(-4.9,4.98)]),
              (3.56,[(-4.9,-3.08),(-4.9,-3.56),(-3.047,-3.56),(-3.047,-3.08)]),
              (7.12,[(-3.047,4.51),(-3.047,5.388),(.05,5.388),(.05,.4),(3.24,.4)]))
    for h,ligne in points:
        q = np.asarray(ligne)*echelle@rotation+centre
        y = profil(appuis,q,2.2,9.34)
        if max(abs(y-2.2-h))>.01:
            raise ValueError(f"Restaurant · palier interrompu à {h:.2f} m")
        gabarit = appuis[(appuis[:,:,1].min(axis=1)<4.41+h)&(appuis[:,:,1].max(axis=1)>2.35+h)]
        obstacles = [enveloppe(t) for t in gabarit]
        degagements(obstacles,[(f"palier {h:.2f}",q,.485)])
    print("Deux volées de 3,56 m, demi-tour et salle à 9,32 m")


if __name__=="__main__":
    verifier(*map(Path,sys.argv[1:]))
