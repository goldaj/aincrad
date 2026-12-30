"""Les vingt plans du labyrinthe du 004 en mètres.

Le programme de terrain et les outils GEOS restent hors de Blender. Ce
passage construit une enveloppe par niveau, puis donne à l'atelier le
sol triangulé, les contours orientés et les repères exacts des escaliers.
"""
from argparse import ArgumentParser
from itertools import pairwise
from math import atan2, cos, dist, hypot, pi, sin, tau
from pathlib import Path
import json

import shapely
from shapely import Point, LineString, box, union_all, affinity

ROOT=Path(__file__).resolve().parents[2]
CENTRE=(-180.,4510.)
PLAN=ROOT/"docs/cartes/004-v1/donnees/interieurs.json"

# Granites, quartz, chaux, oxydes. La famille de pierre, celle des lumières
# et le métal de l'incrustation sont indépendants du tracé et du numéro.
TONS=[
    ("869aa7","94d7e8","bd8f5c"),("afa592","f2be76","49777b"),
    ("78958f","b4efd2","d48757"),("a8a397","ffc374","735176"),
    ("7c8da1","a8daf2","b79973"),("ae9080","ffd79b","548388"),
    ("987672","ff967f","debb87"),("808d8b","87f2de","ae775a"),
    ("6e7184","96accf","a68765"),("b0a896","ffe691","8b4936"),
    ("786e8f","d4abff","d3aa76"),("829eab","79d6ef","a1cac6"),
    ("5c7c78","7ddac8","c68f58"),("baafb4","ffcdb1","427997"),
    ("968674","ffd88a","caa961"),("687984","88cfe4","5ca289"),
    ("85a19d","9fe7ed","956542"),("807480","edb6e0","b49873"),
    ("888593","a9c8e8","b9a594"),("838c98","58bcff","84a5b7"),
]


def local(q):
    return [round(float(q[0])-CENTRE[0],5),round(float(q[1])-CENTRE[1],5)]


def gabarit(a):
    pos=a["stairs"][0]
    return a["spine"][pos["debut"]:]


def normaliser(p):
    return [[round(x,5),round(z,5)] for x,z in p]


def pied(escalier,n):
    r=2.4 if n==20 else 2.25
    q=local(escalier[0])
    centre=[q[0],round(q[1]+(-r if n==20 else r),5)]
    if not all(abs(dist(centre,local(b))-r)<.001 for b in escalier):
        raise ValueError(f"{n} · escalier à relever")
    return centre,r


def approche(points,centre,n):
    # Le plan mène au premier nez de marche. Passer par le flanc ouest
    # de la cage lorsque le segment d'arrivée traverserait le noyau.
    if n==20: return points
    ax,az=points[-2]
    bx,bz=points[-1]
    x,z=centre
    angle=atan2(az-z,ax-x)
    fin=atan2(-2.25,-4.24)
    debut=fin+((angle-fin+pi)%tau-pi)
    nb=max(1,int(abs(debut-fin)/.463)+1)
    arc=[[x+cos(t)*4.802,z+sin(t)*4.802]
          for t in (debut+(fin-debut)*i/nb for i in range(nb+1))]
    return points[:-1]+normaliser(arc)+points[-1:]


def trianguler(forme):
    triangles=shapely.constrained_delaunay_triangles(forme).geoms
    if abs(sum(t.area for t in triangles)-forme.area)>.001:
        raise ValueError("Surface perdue au découpage")
    return [normaliser(list(t.exterior.coords)[:3]) for t in triangles if t.area>1.e-7]


def emplacements(sol,principal,annexes,rond,centre,n):
    """Prendre appui sur deux murs réels. Dégager les croisements."""
    if n==20: return [],[]
    arche=[]
    interieur=[]
    chemin=union_all([LineString(points).buffer(.81) for points in [principal,*annexes]])
    for indice,ligne in enumerate([principal,*annexes]):
        for a,b in pairwise(ligne):
            longueur=dist(a,b)
            compte=int((longueur-1.6)/(7.65 if not indice else 13.))
            if not compte: continue
            u,v=(b[0]-a[0])/longueur,(b[1]-a[1])/longueur
            angle=atan2(u,-v)
            for i in range(compte):
                t=(i+.5)/compte
                x,z=a[0]+u*longueur*t,a[1]+v*longueur*t
                point=Point(x,z)
                if dist(centre,(x,z))<8.39 or (n in (10,18) and abs(x)<15. and abs(z)<11.): continue
                if any(dist((x,z),(f[0],f[1]))<5.68 for f in arche):continue
                lignes=sol.intersection(LineString([(x-v*r,z+u*r) for r in (-8.,8.)]))
                for l in shapely.get_parts(lignes):
                    if l.geom_type!="LineString" or point.distance(l)>.003: continue
                    if not (3.3<=l.length<=6.48):continue
                    p,q=Point(l.coords[0]),Point(l.coords[-1])
                    if any(chemin.distance(t)<.366 or sol.boundary.distance(t)>.018 for t in (p,q)): continue
                    if abs(p.distance(point)-q.distance(point))>.531: continue
                    arche.append([round(x,4),round(z,4),round(angle,6),round(l.length,5)])
    for x,z,w,h,style in rond:
        if style in ("up","down","repos","cache","granit","spirale"): continue
        if dist((x,z),centre)<9.: continue
        if n in (10,18) and abs(x)<15. and abs(z)<11.: continue
        if any(dist((x,z),p[:2])<4.96 for p in interieur):continue
        point=Point(x,z)
        if any(dist((x,z),p[:2])<2.1 for p in arche): continue
        places=[]
        for i in range(8):
            a=i*tau/8
            px,pz=x+.309*w*cos(a),z+.309*h*sin(a)
            if sol.contains(Point(px,pz).buffer(1.05)) and chemin.distance(Point(px,pz))>1.17:
                places.append([round(px,4),round(pz,4),round(a,5)])
        interieur.append([x,z,min(w,h),style,places])
    return arche,interieur


def parcours(n,b):
    e=b["stairs"][0]
    esc=gabarit(b)
    centre,rayon=pied(esc,n)
    origine=b["h"]
    initial=[local(q) for q in b["spine"][:e["debut"]+1]]
    principal=approche(initial,centre,n)
    axe=principal+[local(q) for q in esc[1:]]
    cotes=[.0]*len(principal)+[round(q[2]-origine,5) for q in esc[1:]]
    annexes=[list(map(local,ligne)) for ligne in b["annexes"]]
    pieces=[[*local(q),*q[2:]] for q in b["pieces"]]
    r=b["width"]*.5
    volume=[LineString(principal).buffer(r,cap_style=3,join_style=2)]
    if n<20:
        volume.append(Point(centre).buffer(6.984,quad_segs=12))
    secondaires=[]
    for ligne in annexes:
        d=LineString(ligne).buffer(1.919,cap_style=3,join_style=2)
        secondaires.append(d)
    volume.extend(secondaires)
    for x,z,w,h,style in pieces:
        if style in ("rot","spirale","repos"):
            v=Point(x,z).buffer(w*.5,quad_segs=16 if n==20 else 5)
            if w!=h: v=affinity.scale(v,1.,h/w,origin=(x,z))
        else:
            v=box(x-.5*w,z-.5*h,x+.5*w,z+.5*h)
        volume.append(v)
    # La salle 18 et le refuge 10 sont derrière leur bref embranchement.
    # Les limites de la carte ne ferment pas leurs portes, sur le plan
    # comme dans la simulation.
    if n in [10,18]:
        q=[[12.,0.],[0.,0.]] if n==10 else [[0.,-6.],[9.,-6.]]
        if q not in annexes: annexes.append(q)
        volume.append(LineString(q).buffer(1.381,cap_style=3))
    if n==20:
        # La grille sépare la rotonde et le rectangle. L'intervalle de
        # six mètres laisse passer à la fois le courant et le marcheur.
        volume.extend([Point(centre).buffer(5.763,quad_segs=18),box(-4.281,-3.86,4.193,8.35)])
    sol=union_all(volume,grid_size=.003)
    if sol.geom_type!="Polygon":
        raise ValueError(f"{n} · pièces détachées {[(round(g.area),g.bounds) for g in sol.geoms][:5]}")
    # Replier seulement les lambeaux de mur inférieurs à un chambranle.
    sol=sol.buffer(.093,join_style=2).buffer(-.093,join_style=2).simplify(.027)
    sol=shapely.orient_polygons(sol)
    limites=[normaliser(c.coords) for c in [sol.exterior,*sol.interiors]]
    vide=Point(centre).buffer(4.431,quad_segs=14)
    plafond=sol.difference(vide) if n!=20 else sol
    for ligne in [principal,*annexes]:
        if not sol.covers(LineString(ligne).buffer(.372,quad_segs=4)):
            raise ValueError(f"{n} · passage obstrué {ligne[:2]}")
    if not sol.is_valid: raise ValueError(f"{n} · géométrie invalide")
    H=12.6 if n==20 else 4.6
    if not all(abs(cotes[j+1]-cotes[j])<.171 for j in range(len(cotes)-1)):
        raise ValueError("Hauteur excessive")
    if len(esc)!=e["marches"]+1 or abs(cotes[-1]-H)>.001:
        raise ValueError(f"{n} · volée incomplète")
    j=len(principal)-1
    stations=[["Porte du nord" if n==1 else "Palier bas",*axe[0],
                "La porte donne sur le canyon du quatrième plateau." if n==1 else f"L'escalier redescend au niveau {n-1}."]]
    if n==10: stations.append(["Le refuge",0.,.0,"L'abri est à gauche à mi-chemin dans la galerie droite."])
    elif n==18: stations.append(["La salle dérobée",9.,-6.,"Le passage est à l'est du pilier qui dépasse de la paroi."])
    elif n==20:
        stations.extend([["La rotonde",.0,63.,"De la grille, l’eau redescend vers l’escalier du niveau 19."],
                         ["La chambre des eaux",.0,31.,"La grande salle se prolonge au-delà des portes de granit."]])
    else:
        stations.append([b["name"],*initial[len(initial)//2],"Le fil des chevrons mène à l'escalier."])
    stations.extend([["Pied du colimaçon",*axe[j],"L'escalier tourne autour du noyau en pierre."],
                     ["Porte du 005" if n==20 else "Palier haut",*axe[-1],
                     "Le passage au cinquième plateau est fermé." if n==20 else f"Le seuil en haut des marches mène au niveau {n+1}."]])
    pierre,lueur,metal=TONS[n-1]
    longueur=sum(hypot(dist(a,b),y-z) for (a,b),(y,z) in zip(pairwise(axe),pairwise(cotes)))
    d=dict(nom=f"Tour du 004 · {n:02} · "+b["name"],numero=n,cle="granit%02d"%n,
           axe=axe,cotes=cotes,centre=[CENTRE[0],origine,CENTRE[1]],annexes=annexes,pieces=pieces,
           largeur=b["width"],secondaire=3.838,stations=stations,reperes=[530],
           longueur=round(longueur,3),volees=[],escaliers=[],lueur=lueur,pierre=pierre,
           bas=axe[0],haut=axe[-1],lumieres=[],motifs={},bassins=[],
           spirale=dict(centre=centre,rayon=rayon,debut=j,largeur=e["largeur"],marches=e["marches"]))
    arcs,salles=emplacements(sol,principal,annexes,pieces,centre,n)
    return dict(plan=d,metal=metal,source=b["key"],limites=limites,sol=trianguler(sol),
                arcs=arcs,salles=salles,
                plafond=trianguler(plafond) if n!=20 else [],titre=b["name"])


def construire():
    a=json.loads(PLAN.read_text(encoding="utf-8"))["interiors"]
    precedent=None
    niveaux=[]
    for i in range(1,21):
        b=a["tour-%02d"%i]
        if precedent and b["spine"][0]!=precedent: raise ValueError(f"Rupture au {i}")
        d=parcours(i,b)
        niveaux.append(d)
        precedent=b["spine"][-1]
    if precedent!=[-180.,4510.,100.]: raise ValueError("Aplomb du 005")
    return niveaux


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("sortie",type=Path)
    args=parser.parse_args()
    niveaux=construire()
    print(len(niveaux),"niveaux,",sum(len(n["plan"]["annexes"]) for n in niveaux),"couloirs,",
          sum(len(n["plan"]["pieces"]) for n in niveaux),"pièces,",
          round(sum(n["plan"]["longueur"] for n in niveaux),2),"m")
    args.sortie.write_text(json.dumps(niveaux,separators=(",",":"),ensure_ascii=False)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
