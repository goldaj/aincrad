"""Accès du dernier village. Vérification rapide sur les volumes exportés.

Les appuis et les modèles réemployés ont des origines distinctes. Les lire
dans les mêmes axes que le jeu, sans lancer Blender ni charger le monde.
"""
from pathlib import Path
import json
import sys
sys.path.insert(0,str(Path(__file__).parent))

from gabarit_trajet import Degagement
from relief_jeu import Relief
import rovia_voiles_plan as sud

JEU=Path(__file__).resolve().parents[2]/"jeu"
SECTEURS=("Voiles004","Toilerie004","Ouvrages004","Cordiers004")


def entrees(plan,*,verifier_plan=True):
    acces={}
    for i,nom,points,hauteurs in sud.entrees(plan):
        if verifier_plan:
            n=len(plan["voies"])+list(plan["detours"]).index(nom)
            cotes=plan["cotes_marche"][str(n)]
            if (points!=plan["detours"][nom] or
                cotes!={str(k):h for k,h in enumerate(hauteurs)}):
                raise ValueError(f"{nom} · régénérer les repères de marche")
        acces[nom]=[(x,y,z) for (x,z),y in zip(points,hauteurs,strict=True)]
    # Le dernier tronçon de la voie 13 arrive par l'autre côté du puits.
    # La sonde du jeu vérifie aussi la section basse du ponton (eau, puis bois).
    pave=plan["voies"][13][-3:]
    acces["arrivee"]=[(x,sud.DALLES,z) for x,z in pave[:-1]]+[
        (x,sud.DALLES+.101,z) for x,z in [sud.dehors(1.309,-1.511),pave[-1]]]
    terrain=Relief(JEU.parent)
    acces["coteau"]=[(x,terrain.hauteur(x,z),z) for x,z in plan["voies"][13][6:-2]]
    return acces


def verifier():
    plan=json.loads((JEU/"monde/rovia.json").read_text(encoding="utf-8"))
    doc=json.loads((JEU/"monde/quartiers_rovia.json").read_text(encoding="utf-8"))
    registre={"chantiers":{k:doc["chantiers"][k] for k in SECTEURS}}
    art=JEU/"art/rovia"
    chemins=entrees(plan)
    espace=Degagement(chemins)
    for chantier in registre["chantiers"].values():
        espace.lire(art,chantier["lots"])
    cles=sorted({cle for secteur in registre["chantiers"].values() for cle in secteur["instances"]})
    espace.lire(art,cles,registre)
    espace.verifier("Dernier village")


def avant_export(lots):
    from importlib import import_module
    from gabarit_blender import examiner
    plan=json.loads((JEU/"monde/rovia.json").read_text(encoding="utf-8"))
    chemins=entrees(plan,verifier_plan=False)
    for nom in lots:
        if nom not in ("voiles","toilerie","ouvrages","cordiers"):raise ValueError(nom)
        def controler(g):
            espace=Degagement(chemins)
            examiner(espace,g,JEU/"art/rovia")
            espace.verifier(g.nom)
        getattr(import_module("rovia_"+nom),nom)(JEU.parent,controle=controler)


if __name__=="__main__":
    if "--" in sys.argv:
        avant_export(sys.argv[sys.argv.index("--")+1:] or ["toilerie"])
    else:
        verifier()
