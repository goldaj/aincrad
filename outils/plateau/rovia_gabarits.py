"""Accès aux lieux et liaisons de Rovia. Contrôle sur les volumes exportés.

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


def verifier_traces(plan,chemins):
    for nom,pts in chemins.items():
        n=len(plan["voies"])+list(plan["detours"]).index(nom)
        if (plan["detours"][nom]!=[[x,z] for x,y,z in pts] or
            plan["cotes_marche"][str(n)]!={str(i):y for i,(_,y,_) in enumerate(pts)}):
            raise ValueError(f"{nom} · régénérer les repères de marche")


def entrees(plan,*,verifier_plan=True):
    acces={}
    for i,nom,points,hauteurs in sud.entrees(plan):
        acces[nom]=[(x,y,z) for (x,z),y in zip(points,hauteurs,strict=True)]
    if verifier_plan: verifier_traces(plan,acces)
    # Le dernier tronçon de la voie 13 arrive par l'autre côté du puits.
    # La sonde du jeu vérifie aussi la section basse du ponton (eau, puis bois).
    pave=plan["voies"][13][-3:]
    acces["arrivee"]=[(x,sud.DALLES,z) for x,z in pave[:-1]]+[
        (x,sud.DALLES+.101,z) for x,z in [sud.dehors(1.309,-1.511),pave[-1]]]
    terrain=Relief(JEU.parent)
    acces["coteau"]=[(x,terrain.hauteur(x,z),z) for x,z in plan["voies"][13][6:-2]]
    return acces


def venelles(plan,*,verifier_plan=True):
    from rovia_calfat_plan import venelles as passages
    chemins=dict(passages())
    if verifier_plan: verifier_traces(plan,chemins)
    # Les barques doivent encore passer sous le pont.
    chemins["chenal"]=[(963.,1.,-2759.),(963.,1.,-2707.)]
    return chemins


def cadran(plan,*,verifier_plan=True):
    from rovia_cadran_plan import axes, PARVIS
    chemins=dict(axes())
    if verifier_plan: verifier_traces(plan,chemins)
    x,y,z=PARVIS
    chemins["loge_ouest_est"]=[(x-4.141,y,z),(x+4.141,y,z)]
    chemins["loge_nord_sud"]=[(x,y,z-3.739),(x,y,z+3.841)]
    return chemins


def semences(plan,*,verifier_plan=True):
    from rovia_semences_plan import axes,depuis_restaurant
    chemins=dict(axes())
    if verifier_plan: verifier_traces(plan,chemins)
    chemins["depuis_la_table"]=depuis_restaurant()
    return chemins


ZONES={
    "village":("Dernier village",entrees,SECTEURS),
    "calfat":("Quartier des calfats",venelles,("Calfat004","Chantier004")),
    "cadran":("Chambre des heures",cadran,("Cadran004",)),
    "usco":("Du restaurant au jardin",semences,("Usco",)),
}


def verifier(zone="village"):
    plan=json.loads((JEU/"monde/rovia.json").read_text(encoding="utf-8"))
    doc=json.loads((JEU/"monde/quartiers_rovia.json").read_text(encoding="utf-8"))
    libelle,traces,secteurs=ZONES[zone]
    registre={"chantiers":{k:doc["chantiers"][k] for k in secteurs}}
    art=JEU/"art/rovia"
    espace=Degagement(traces(plan))
    for chantier in registre["chantiers"].values():
        espace.lire(art,chantier["lots"])
    cles=sorted({cle for secteur in registre["chantiers"].values() for cle in secteur["instances"]})
    espace.lire(art,cles,registre)
    espace.verifier(libelle)


def avant_export(lots):
    from importlib import import_module
    from gabarit_blender import examiner
    plan=json.loads((JEU/"monde/rovia.json").read_text(encoding="utf-8"))
    for nom in lots:
        zone="village" if nom in ("voiles","toilerie","ouvrages","cordiers") else nom
        if zone not in ZONES or nom=="village": raise ValueError(nom)
        chemins=ZONES[zone][1](plan,verifier_plan=False)
        def controler(g):
            espace=Degagement(chemins)
            examiner(espace,g,JEU/"art/rovia")
            espace.verifier(g.nom)
        getattr(import_module("rovia_"+nom),nom)(JEU.parent,controle=controler)


if __name__=="__main__":
    if "--" in sys.argv:
        avant_export(sys.argv[sys.argv.index("--")+1:] or ["toilerie"])
    elif len(sys.argv)==2 and sys.argv[1] in ZONES:
        verifier(sys.argv[1])
    elif len(sys.argv)==1:
        verifier()
    else:
        raise SystemExit("rovia_gabarits.py [village|calfat|cadran|usco]")
