"""Ancrages de la carte, au pied de la capsule et à hauteur de joueur.

L'identité documentaire ne dépend pas du point de prise de vue. Les
coordonnées du lieu subsistent même quand un passage impose du recul.
"""
import json
from pathlib import Path

# Est, hauteur, sud, est et sud visés, inclinaison en radians.
POSES = {
    "seuil": (-181.37,58.,4511.3,640.,3730.,-.039),
    "karluin": (640.,19.,3750.,640.,3730.,.131),
    "auvents": (752.,19.,3739.,781.,3740.,.098),
    "blink": (331.,19.,3800.,300.,3800.,-.069),
    "parvis": (380.,19.,3552.,356.,3539.,.044),
    "catacombes": (560.,19.,3443.,560.,3423.,.064),
    "chapelle": (285.,5.,3165.,285.,3154.,.058),
    "vieux": (1260.,49.,3573.,1260.,3520.,.165),
    "remontee": (-240.,32.,355.,-240.,340.,-.143),
    "mananarena": (0.,30.,270.,0.,0.,-.114),
    "mine": (0.,9.,24.,0.,0.,.037),
    "cafe": (151.,13.2,-79.,145.,-84.,.018),
    "shiyaya": (-700.,26.,-2616.,-700.,-2650.,.066),
    "bains": (-757.,26.,-2691.,-768.,-2691.,.04),
    "mort": (1960.,33.,-1630.,2110.,-1740.,.031),
    "mur": (3585.5,17.,-3207.5,3585.21,-3215.55,.238),
    "dedale": (2773.,17.,-3091.,2789.,-3127.,.147),
    "bas": (3138.75,17.,-3485.,3150.,-3500.,.188),
    "balcon": (3360.,35.4,-3360.,3462.,-3436.,-.147),
    "haut": (3165.,35.4,-3488.75,3150.,-3500.,.065),
    "tour": (3154.,17.,-3424.8,3150.,-3500.,.369),
    "arches": (-3330.,31.,-1475.,-3330.,-1490.,.233),
    "forum": (-2680.,39.,1430.,-2680.,1405.,.077),
    "verriere": (3460.,32.,861.,3460.,820.,.147),
    "fouilles": (2040.,29.,2499.,2040.,2480.,.044),
    "citerne": (-1630.,31.,-3845.,-1630.,-3860.,-.113),
    "four": (-3933.,43.,120.,-3950.,120.,.083),
}
AUTRES = [
    ("battants","Relief de la forteresse",(-176.53,58.,4506.69,-183.48,4513.31,.13),
     "La porte du colimaçon porte un château en relief. Les tours en bronze font face aux quartiers du sud."),
]


def completer(d):
    d["stations"]=d["stations"][:len(POSES)]
    assert [s[4] for s in d["stations"]]==list(POSES)
    d["poses"]=list(POSES.values())
    for cle,nom,p,notice in AUTRES:
        d["stations"].append([nom,p[0],p[2],notice,cle,"Extrapolation"])
        d["poses"].append(p)
    d["sous_roche"]=[601+i for i,s in enumerate(d["stations"]) if s[4] in ("chapelle",)]
    assert len(d["stations"])==len({s[4] for s in d["stations"]})==len(d["poses"])<100


if __name__=="__main__":
    fichier=Path(__file__).resolve().parents[2]/"jeu/monde/karluin.json"
    d=json.loads(fichier.read_text(encoding="utf-8"))
    completer(d)
    fichier.write_text(json.dumps(d,ensure_ascii=False,separators=(",",":"),allow_nan=False)+"\n",
                       encoding="utf-8",newline="\n")
    print("Départs",len(d["stations"]))
