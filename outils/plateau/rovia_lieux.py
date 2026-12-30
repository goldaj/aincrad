"""Départs et trajets propres à la réalisation 3D, en complément des points de l'atlas."""
from __future__ import annotations

import json
from math import cos, sin, pi
from pathlib import Path


def vire(t):
    angle=(114.-59.*t)*pi/180.
    h=1.145+11.495*max(.0,min(1.,(t-.064)/.837))
    s=max(.0,min(1.,(t-.638)/.36))
    rayon=30.83-1.42*sin(pi*t)+3.71*s*s*(3.-2.*s)
    return (rayon*cos(angle)-1080.,h,rayon*sin(angle)-4140.)


# La cible visée et l'appui sont enregistrés séparément. Les indices restent
# permanents, même si les groupes de la carte changent d'ordre.
VIRE=vire(1.)
DETOURS=[
    ("vire","Balcon des embruns","Une corniche monte entre la nappe et la pierre. Le passage redescend jusqu’à la barque, au sud de l’îlot.",
     (*VIRE,-1080.,-4141.,-.218)),
    ("gondoles","Arc des gondoles","Les proues encadrent la grande arche. Derrière elle, le campanile marque l’approche du bassin.",
     (1041.1,1.,-3020.45,1039.54,-2987.,.093)),
    ("palan","Sous le palan","Une barque d’ivoire attend au fond de la cale. Les marches de l’atelier remontent vers les quais.",
     (966.96,1.48,-2688.468,963.24,-2693.2,-.309)),
    ("entree_nord","La ville sur l’eau","Depuis la rivière, le canal passe entre les débarcadères et rejoint la place de transfert.",
     (1040.,1.,-3243.,1040.73,-3185.,.124)),
]


def completer(d):
    d["stations"]=d["stations"][:35]
    d["poses"]=d["poses"][:35]
    d["poses"][10]=[811.,3.,-2677.25,812.,-2698.,.166]
    for ident,nom,description,pose in DETOURS:
        x,h,z,a,b,p=pose
        d["stations"].append([nom,round(x,3),round(z,3),description,ident,"Extrapolation"])
        d["poses"].append([round(v,4) for v in pose])
    # Les débarcadères de la porte orientale laissent le fil d'eau libre.
    if d["voies"][14][0]==[1348,-2920]:
        d["voies"][14]=[[1342.,-2912.], [1348.,-2912.], [1357.,-2912.], [1365.,-2912.],
                        *d["voies"][14][4:]]
    # La gondole de l'atelier est tenue à tribord. Accoster à bâbord.
    d["voies"][20]=[[963.,-2766.],[963.,-2722.],[963.,-2707.],[961.81,-2699.],
                    [961.81,-2694.],[961.81,-2688.69],[961.81,-2685.],[961.81,-2683.]]
    d["detours"]={"balcon":[[round(x,4),round(z,4)] for x,y,z in
                             [vire(j/72.) for j in range(73)]]}
    if len(set(t[4] for t in d["stations"]))!=len(d["stations"]): raise ValueError("Identifiant en double")


if __name__=="__main__":
    fichier=Path(__file__).resolve().parents[2]/"jeu/monde/rovia.json"
    d=json.loads(fichier.read_text(encoding="utf-8"))
    completer(d)
    fichier.write_text(json.dumps(d,separators=(",",":"),ensure_ascii=False)+"\n",encoding="utf-8",newline="\n")
    print(len(d["stations"]),"départs et",len(d["detours"]),"détours du jeu")
