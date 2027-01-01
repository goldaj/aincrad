"""Lecture des plans de tour de l'atlas et préparation des maillages hors Blender."""
from argparse import ArgumentParser
from itertools import pairwise
from math import cos, sin, dist, hypot, tau
import json
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
PALETTES = (
    ("b28a62","ffbf67","a96632"),
    ("d6b694","ffe59f","996146"),
    ("6e8193","82deed","87b3ac"),
    ("a7987c","ffe6b7","608d90"),
    ("b58470","ffa466","ca8343"),
    ("898796","87cceb","794935"),
    ("5b7999","8eeaff","d9a25c"),
    ("7788a0","b7edfe","d1b988"),
    ("627381","ffb969","8eaeaf"),
    ("637991","afe3ff","a59678"),
)


def vecteur(a,b):
    d = dist(a,b)
    return [round((v-u)/d,7) for u,v in zip(a,b)]


def local(q,centre):
    return [round(a-b,5) for a,b in zip(q,centre)]


def convertir(plan,pied,parvis,prefixe,palette):
    """Les cartes donnent X, Z et la cote depuis la première dalle.

    Les repères du modèle sont locaux au palier. Le trajet conserve tous les
    nez de marche, même quand les deux extrémités se superposent en plan.
    """
    n = plan["level"]
    x,z = plan["fit"][:2]
    base = plan["h"]
    axe = [local(q,(x,z)) for q in plan["spine"]]
    cotes = [round(q[2]-base,5) for q in plan["spine"]]
    annexes = [[local(q,(x,z)) for q in ligne] for ligne in plan["annexes"]]
    pieces = [[*local(q,(x,z)),*q[2:]] for q in plan["pieces"]]
    e, = plan["stairs"]
    depart,fin = e["debut"],e["fin"]
    if fin!=len(axe)-1 or fin-depart!=e["marches"] or cotes[-1]!=plan["height"]:
        raise ValueError(f"{n} · mauvais raccord de la volée")
    centres = [q[:2] for q in pieces if q[4] in ("up","spirale")]
    if len(centres)!=1:
        raise ValueError(f"{n} · centre de la cage inconnu")
    centre, = centres
    r = round(dist(axe[depart],centre),5)
    if any(abs(dist(q,centre)-r)>.0001 for q in axe[depart:]):
        raise ValueError(f"{n} · volée non circulaire")
    longueur = sum(hypot(dist(a,b),y-z0) for (a,b),(y,z0) in zip(pairwise(axe),pairwise(cotes)))
    pierre,lueur,metal = palette
    stations = [[s["name"],*local(s["point"],(x,z)),s["txt"]] for s in plan["stations"]]
    stations.insert(-1,["Pied du colimaçon",*axe[depart],f"{e['marches']} marches suivent le tracé du plan."])
    return dict(nom=f"Tour du désert · {n:02} · "+plan["name"],numero=n,cle=f"{prefixe}{n:02}",
                axe=axe,cotes=cotes,centre=[x,round(pied+base,5),z],annexes=annexes,pieces=pieces,
                largeur=plan["width"],secondaire=round(plan["width"]*.94,4),stations=stations,
                reperes=[parvis],longueur=round(longueur,3),volees=[],escaliers=[],bassins=[],
                pierre=pierre,lueur=lueur,metal=metal,bas=axe[0],haut=axe[-1],lumieres=[],motifs={},
                regard_bas=vecteur(*axe[:2]),regard_haut=vecteur(axe[-1],axe[-2]),
                spirale=dict(centre=centre,rayon=r,debut=depart,largeur=e["largeur"],
                             marches=e["marches"],tours=e["tours"]))


def plans(carte,parvis):
    source = json.loads((carte/"donnees/interieurs.json").read_text(encoding="utf-8-sig"))
    liste = list(source["interiors"].values())
    niveaux = sorted((b for b in liste if b["key"].startswith("tour-")),key=lambda b:b["level"])
    if [v["level"] for v in niveaux]!=list(range(1,11)) or niveaux[-1]["chambre"]!="etoile":
        raise ValueError("Édition de la tour du désert modifiée")
    for a,b in pairwise(niveaux):
        if a["spine"][-1]!=b["spine"][0] or a["next"]!=b["key"] or b["prev"]!=a["key"]:
            raise ValueError(f"{a['key']} et {b['key']} · jonction rompue")
    if niveaux[-1]["spine"][-1]!=[3360.,2720.,100.]:
        raise ValueError("Aplomb du 007 à reprendre")
    return [convertir(b,13.,parvis,"dunes",palette) for b,palette in zip(niveaux,PALETTES,strict=True)]


def registre(liste):
    return {"format":"aincrad.dunes/1","niveaux":{str(t["numero"]):t for t in liste}}



def enveloppe(d, rayon, pans, *, chambre=False, entree=False, soupiraux=()):
    """Plan métrique des circulations et chambres, sans modification de l'axe.

    Le lecteur SVG des cartes retient 94 % pour les chemins secondaires et
    des abouts ronds. Les bouts sont coupés au fût sauf l'embrasure d'entrée.
    """
    import shapely as sh
    from shapely import Point, LineString, Polygon, box
    from granit_plan import normaliser, trianguler

    def disque(q,r):
        return Point(q).buffer(r,quad_segs=12)

    contour = Polygon([(rayon*sin(tau*i/pans),-rayon*cos(tau*i/pans)) for i in range(pans)])
    escalier = d["spirale"]
    centre = escalier["centre"]
    n = d["numero"]
    principal = d["axe"][:escalier["debut"]+1]
    chemins = [principal,*d["annexes"]]
    corridors = [LineString(voie).buffer(.5*(d["secondaire"] if j else d["largeur"]),quad_segs=4)
                 for j,voie in enumerate(chemins)]
    for x,z,w,h,style in d["pieces"]:
        if style in ("rot","spirale","up","down"):
            piece = sh.affinity.scale(disque((x,z),.5),w,h,origin=(x,z))
        else:
            piece = box(x-.5*w,z-.5*h,x+.5*w,z+.5*h)
        corridors.append(piece)
    forme = contour if chambre else sh.union_all(corridors,grid_size=.0001).intersection(contour)
    if entree:
        # La dalle continue dans la feuillure de la porte, à l'aplomb du seuil.
        x,z = principal[0]
        u,v = d["regard_bas"]
        forme = forme.union(LineString([(x-1.11*u,z-1.11*v),(x+1.23*u,z+1.23*v)]).buffer(
            d["largeur"]*.5,cap_style=2))
    if not forme.is_valid or forme.geom_type!="Polygon":
        raise ValueError(f"{n} · volume à raccorder {forme.geom_type}")
    sol = sh.orient_polygons(forme.simplify(.004))
    limites = [normaliser(c.coords) for c in (sol.exterior,*sol.interiors)]
    if not all(sol.covers(LineString(ligne).buffer(.44)) for ligne in chemins):
        raise ValueError(f"{n} · passage obstrué")
    # Une ouverture verticale indépendante du plan de marche suit chaque cage.
    puits = disque(centre,escalier["rayon"]+escalier["largeur"]/2+.115)
    if not sol.covers(puits):
        raise ValueError(f"{n} · cage trop étroite")
    ouvertures = [puits]
    ouvertures.extend(disque(p,r) for p,r in soupiraux)
    plafond = sol.difference(sh.union_all(ouvertures))
    return dict(plan=d,metal=d["metal"],limites=limites,sol=trianguler(sol),plafond=trianguler(plafond),
                arcs=arches(sol,chemins,centre) if not chambre else [],
                trappes=[normaliser(g.exterior.coords) for g in ouvertures],
                aire=round(sol.area,4))


def arches(sol,chemins,centre):
    """Repérer deux appuis sur des murs opposés, hors des intersections."""
    from shapely import Point, LineString, get_parts, union_all
    from math import atan2
    axes = union_all([LineString(l) for l in chemins])
    resultat = []
    for j,voie in enumerate(chemins):
        for a,b in pairwise(voie):
            largeur = dist(a,b)
            u,v = vecteur(a,b)
            nombre = int((largeur+1.16)/(6.63 if not j else 9.223))
            for k in range(nombre):
                x,z = a[0]+u*largeur*(k+.5)/nombre,a[1]+v*largeur*(k+.5)/nombre
                if dist(centre,(x,z))<3.831 or dist((x,z),chemins[0][0])<2.32:
                    continue
                if any(dist((x,z),p[:2])<4.2 for p in resultat):
                    continue
                ligne = LineString([(x-v*r,z+u*r) for r in (-5.53,5.53)])
                for s in get_parts(sol.intersection(ligne)):
                    if s.geom_type!="LineString" or s.distance(Point(x,z))>.001 or not 1.94<s.length<5.44:
                        continue
                    a0,b0 = s.coords[0],s.coords[-1]
                    if any(Point(p).distance(axes)<.943 for p in (a0,b0)):
                        continue
                    if min(dist(p,(x,z)) for p in (a0,b0))<.952:
                        continue
                    resultat.append([round((a0[0]+b0[0])/2,5),round((a0[1]+b0[1])/2,5),
                                     round(atan2(u,-v),7),round(s.length,5)])
    return resultat



def preparer(carte,parvis):
    niveaux = plans(carte,parvis)
    spec = json.loads((carte/"tour.json").read_text(encoding="utf-8-sig"))
    if spec["facettes"]!=5 or spec["hauteur"]!=100 or len(spec["niveaux"])!=len(niveaux):
        raise ValueError("Revoir les dimensions du fût du désert")
    # La diagonale de 50 m est celle du pentagone intérieur (C279).
    # Le fût extérieur de la carte emploie le diamètre arrondi à 52,60 m.
    rayon = 25./sin(tau/5)
    puits={4:[((0,-11),1.706),((0,7),1.952)]}
    return [enveloppe(d,rayon,spec["facettes"],entree=d is niveaux[0],
                      chambre=d is niveaux[-1],soupiraux=puits.get(d["numero"],()))
            for d in niveaux]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("sortie",type=Path)
    parser.add_argument("--parvis",type=int,default=707)
    parser.add_argument("--carte",type=Path,default=RACINE/"docs/cartes/006-v1")
    args = parser.parse_args()
    donnees = preparer(args.carte,args.parvis)
    args.sortie.parent.mkdir(parents=True,exist_ok=True)
    args.sortie.write_text(json.dumps(donnees,ensure_ascii=False,separators=(",",":"),allow_nan=False)+"\n",
                          encoding="utf-8",newline="\n")
    print(len(donnees),"dessins,",
          sum(len(t["plan"]["annexes"]) for t in donnees),"embranchements,",
          sum(t["plan"]["spirale"]["marches"] for t in donnees),"marches")


if __name__=="__main__":
    main()
