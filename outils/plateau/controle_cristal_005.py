"""Dégagements dans le fût et sur ses deux chemins, d'après les GLB exportés."""
from pathlib import Path
import json
import numpy as np

from gabarit_trajet import Degagement
from karluin_cristal_plan import donnees,MARCHES

RACINE=Path(__file__).resolve().parents[2]


def verifier():
    art=RACINE/"jeu/art/karluin"
    dossier=RACINE/"jeu/monde"
    d=json.loads((dossier/"cristal.json").read_text(encoding="utf-8"))
    reference=donnees(d["lumieres"])
    assert d==json.loads(json.dumps(reference)),"Ancien plan du cristal"
    trajets={cle:pts for cle,_,pts in d["troncons"]}
    assert len(trajets)==len(d["troncons"])
    trajets["porte-haute"]=d["seconde"]
    test=Degagement(trajets)
    test.lire(art,["tour_cristal"])
    test.verifier("Cristal")
    plan=json.loads((dossier/"karluin.json").read_text(encoding="utf-8"))
    points=[(x,17.,z) for x,z in plan["voies"][0][830:]]
    etapes=[]
    n=0
    for i,(x,z) in enumerate(plan["voies"][10]):
        if i>=144: etapes.append((x,17.+18.4*n/106.,z))
        n+=MARCHES.get(i-146,0)
    assert n==106 and points[-1]==tuple(plan["poses"][17][:3])
    assert np.allclose(etapes[-1],plan["poses"][19][:3])
    exterieur=Degagement({"voie-basse":points,"ronde":etapes})
    exterieur.lire(art,["fut"]+["ronde%d"%k for k in range(7)])
    registre=json.loads((dossier/"quartiers_karluin.json").read_text(encoding="utf-8"))
    exterieur.lire(art,["gueules"])
    exterieur.lire(art,["enceintes","metopes"],registre)
    exterieur.verifier("Dédale")


if __name__=="__main__":
    verifier()
