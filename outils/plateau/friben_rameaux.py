"""Bosquets de l'île. Recette lancée après la fabrication du relief."""
import json
from fabrique_blender import Fabrique,ROOT,point
from relief_jeu import Relief
import friben_rameaux_bois as bois
import friben_rameaux_plan as plan
import friben_rameaux_tronc as arbre
import friben_rameaux_cle as sanctuaire
import friben_rameaux_jardins as jardins

REFERENCE=ROOT/"docs/cartes/008-v1/donnees/traces.json"


def construire(racine,nom="RameauxFriben"):
    d=json.loads(REFERENCE.read_bytes())
    sol=Relief(racine,"friben")
    g=Fabrique(nom,"friben",racine)
    if d["voies"][7]["trace"]!=sol.plan["voies"][7]:raise ValueError("Piste des branches différente du plan")
    for k in range(len(bois.NOMS)):bois.spécimen(g,k)
    for i in plan.CENTRES:bois.versants(g,sol,i)
    arbre.construire(g)
    sanctuaire.construire(g,sol)
    jardins.bosquet(g,sol)
    jardins.serres(g)
    jardins.pierres(g,sol)
    g.finir(point(-1350.,64.,-1780.),75.,appuis=[bois.BANQUE])
