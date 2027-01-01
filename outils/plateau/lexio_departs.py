"""Ancrage des regards dans les décors du 007 et sur le relief réellement exporté."""
from pathlib import Path
import json
import shutil

from relief_jeu import Relief
from raccords_plan import edition
from lexio_ponts_plan import Travee

# Pied en X,Y,Z, cible en X,Z et tangage. Les autres stations se placent
# sur le relief et visent le prochain élément choisi sur la carte.
POSES = {
    "seuil": (4190.834,17.025,-1053.676,4186.616,-1045.275,-.0197),
    "lexio": (3862.18,18.04,140.,3860.,180.,.096),
    "enseigne": (3754.,18.,316.,3749.78,314.85,.194),
    "tripla": (-2335.,12.019,-2640.165,-2360.,-2689.,.195),
    "eglise": (-2357.889,12.044,-2682.382,-2358.58,-2697.111,.262),
    "boutique": (-2304.667,12.044,-2595.829,-2301.081,-2585.312,.029),
    "etang": (-1765.5894,1.392,-2901.5411,-1760.,-2930.,.035),
    "verdia": (2813.937,10.462,1721.224,2831.36,1732.991,.29),
    "volupta": (565.,17.,3442.,548.,3462.,.087),
    "fontaine": (565.,17.,3474.,548.,3462.,.085),
    "marches": (565.,17.,3566.,565.,3885.,-.081),
    "basse": (565.,None,3766.,565.,3885.,-.026),
    "casino": (800.,12.,3554.,800.,3600.,.156),
    "cour": (800.,12.,3500.,818.,3497.,.032),
    "ecurie": (800.,None,3482.,810.,3477.,.037),
    "plage": (325.,None,3950.,375.,4050.,-.061),
    "mer": (565.,None,3885.,770.,4280.,-.033),
    "pramio": (-2270.,15.,2700.,-2281.14,2726.25,.214),
    "lac": (-2370.18,1.61,3072.12,-2365.287,3078.577,.215),
    "bois": (51.05,3.55,925.3,36.,855.,.057),
    "harin": (-145.,3.55,68.,-145.,5.,.172),
    "piliers": (-145.,3.55,157.,-145.,131.,.096),
    "source": (520.,2.35,-4040.,542.8,-4026.4,.069),
    "pentes": (2950.,20.,-2110.,2967.61,-2091.78,.102),
    "col": (-880.,14.54,-3840.,-870.52,-3860.29,.061),
    "belvedere": (-3370.,19.05,2010.,-3375.7,2011.86,.057),
    "tour": (-4387.96,11.,109.39,-4389.43,109.69,.062),
}
TABLIERS = {"12":10.39, "13":3.55, "14":3.55, "15":3.55}
VUES = {"nord":"torrent","torrent":"tripla","sud":"verdia","aval":"pramio",
        "median":"harin","plaine":"os","os":"aiguilles","aiguilles":"tour",
        "salines":"mer"}


def appliquer(d, relief):
    pts = {a[4]:a[1:3] for a in d["stations"]}
    if list(pts)[30]!="tour" or set(pts)!=POSES.keys()|VUES.keys() or POSES.keys()&VUES.keys():
        raise ValueError("Édition ou ordre des stations du 007 différent")
    ponts = {p.cle:p for p in (Travee(d,i) for i in range(len(d["ponts"])))}
    poses = []
    for cle in pts:
        x,y,z,u,v,regard = POSES[cle] if cle in POSES else (pts[cle][0],None,pts[cle][1],*pts[VUES[cle]],.018)
        if cle in ponts:
            x,y,z,u,v,regard = ponts[cle].pose(*pts[cle],1)
        if y is None:
            y = round(float(relief.hauteur(x,z)), 4)
        if (x-u)**2+(z-v)**2 < .25:
            raise ValueError("Visée absente à "+cle)
        poses.append([x,y,z,u,v,regard])
    d.update(premier=801, poses=poses, sous_roche=[], pieces=[], lumieres=[], axe=d["voies"][0])
    d["sondes"] = relief.sondes_trajets(tabliers=TABLIERS)


def enregistrer(nom, d):
    nom.write_text(json.dumps(d,ensure_ascii=False,separators=(",",":"),allow_nan=False)+"\n",
                   encoding="utf-8",newline="\n")


if __name__=="__main__":
    racine = Path(__file__).resolve().parents[2]
    nom = racine/"jeu/monde/lexio.json"
    d = json.loads(nom.read_bytes())
    appliquer(d, Relief.depuis_disque(nom.with_suffix(".bin"),d))
    enregistrer(nom,d)
    shutil.copyfile(racine/"docs/cartes"/edition(7)/"plan.webp",racine/"jeu/art/lexio/carte.webp")
    print(len(d["poses"]), "vues de Lexio")
