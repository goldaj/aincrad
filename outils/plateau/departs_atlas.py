"""Ancrer les stations d'une carte dans les volumes, sans changer l'ordre du plan."""
from pathlib import Path
import json
import shutil
from relief_jeu import Relief
from raccords_plan import edition


def preparer(d, relief, *, numero, parvis, poses, vues, ponts=(), tabliers=None):
    points = {a[4]:a[1:3] for a in d["stations"]}
    if len(points)!=len(d["stations"]) or list(points)[parvis]!="tour":
        raise ValueError(f"Ordre des stations du {numero:03} différent")
    if set(points)!=poses.keys()|vues.keys() or poses.keys()&vues.keys():
        raise ValueError(f"Regards du {numero:03} incomplets ou en double")
    travees = {p.cle:p for p in ponts}
    if not travees.keys()<=vues.keys():
        raise ValueError("Un pont masque un départ explicite")
    resultat = []
    for cle,point in points.items():
        if cle in travees:
            x,y,z,u,v,regard = travees[cle].pose(*point,1)
        elif cle in poses:
            x,y,z,u,v,regard = poses[cle]
        else:
            x,z = point
            u,v = points[vues[cle]]
            y,regard = None,.018
        if y is None:
            y = round(float(relief.hauteur(x,z)),4)
        if (x-u)**2+(z-v)**2<.25:
            raise ValueError("Visée absente à "+cle)
        resultat.append([x,y,z,u,v,regard])
    d.update(premier=(numero+1)*100+1, poses=resultat, sous_roche=[], pieces=[], lumieres=[], axe=d["voies"][0])
    d["sondes"] = relief.sondes_trajets(tabliers=tabliers)


def enregistrer(nom, d):
    nom.write_text(json.dumps(d,ensure_ascii=False,separators=(",",":"),allow_nan=False)+"\n",
                   encoding="utf-8",newline="\n")


def repositionner(numero, cle, appliquer):
    racine = Path(__file__).resolve().parents[2]
    fichier = racine/"jeu/monde"/(cle+".json")
    d = json.loads(fichier.read_bytes())
    appliquer(d, Relief.depuis_disque(fichier.with_suffix(".bin"),d))
    enregistrer(fichier,d)
    dest = racine/"jeu/art"/cle/"carte.webp"
    dest.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(racine/"docs/cartes"/edition(numero)/"plan.webp",dest)
    print(len(d["poses"]), "vues de",cle)
