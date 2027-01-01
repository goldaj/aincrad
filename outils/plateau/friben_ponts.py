"""Lac du 008. Deux tabliers et leurs postes intérieurs, sans personnages."""
import json
from fabrique_blender import Fabrique,ROOT,point
from relief_jeu import Relief
from friben_ponts_plan import Travee
from friben_ponts_tabliers import Pont,ajours,treilles,écueils,PANNEAUX

REFERENCE=ROOT/"docs/cartes/008-v1/donnees/traces.json"


def construire(racine,nom="PontsFriben"):
    d=json.loads(REFERENCE.read_bytes())
    g=Fabrique(nom,"friben",racine)
    sol=Relief(racine,"friben")
    ajours(g)
    for i in range(2):
        t=Travee(d,i)
        Pont(g,t).construire()
        écueils(g,t)
        if not i:treilles(g,t)
        import friben_ponts_tours as tours
        from friben_ponts_portes import seuil,abord
        if t.nord:tours.croix(g,t)
        else:
            tours.chambre(g,t)
            tours.loge(g,t)
        seuil(g,i)
        abord(g,t,sol)
    g.finir(point(0.,13.,3310.),83.,appuis=[PANNEAUX])
