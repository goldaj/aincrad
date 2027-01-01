"""Volumes libres du vieux château, à la surface et sous le pont de l'est."""
from pathlib import Path
from math import hypot
import json

from karluin_gabarit_site import verifier_site
import karluin_vieux_plan as site


def verifier(dossier,cles):
    racine=Path(__file__).resolve().parents[2]
    d=json.loads((racine/"jeu/monde/karluin.json").read_text(encoding="utf-8"))
    chemins={**site.parcours_bas(),**site.parcours_haut()}
    for i in (5,9):
        chemins[f"voie_{i}"]=[(x,site.COUR,z) for x,z in d["voies"][i] if hypot(x-1260,z-3520)<149.]
    verifier_site(chemins,"Vieux château",cles,
                  instances=["JardinDesNeufSons005","LesTroisHerses005","LogeDuCouchant005",
                             "LicesDesTroisHerses005"],dossier=dossier,limite=108.44)
    for v in site.GRANDE+site.DESCENTE+site.ROTONDE:
        a,b=v.debut,v.fin
        if not (abs(b[1]-a[1])/v.marches < .181 and abs(b[1]-a[1])/hypot(b[0]-a[0],b[2]-a[2]) < .55):
            raise ValueError(f"Hauteur ou pente des marches · {v}")


if __name__=="__main__":
    verifier(Path(__file__).resolve().parents[2]/"jeu/art/karluin",
             ["fondeurs","clefs","creuset","herses","courtine","donjon","grand_degre","miroirs","lices"])
