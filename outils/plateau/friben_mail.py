"""Jardins de l'intérieur et une avancée sur la couronne occidentale."""
import json
from fabrique_blender import Fabrique,ROOT,point
from relief_jeu import Relief
import friben_mail_bosquets as bosquets
import friben_mail_allee as parc
import friben_mail_eau as galeries
import friben_mail_rives as rives

REFERENCE=ROOT/"docs/cartes/008-v1/donnees/traces.json"


def construire(racine,nom="MailFriben"):
    carte=json.loads(REFERENCE.read_bytes())
    sol=Relief(racine,"friben")
    g=Fabrique(nom,"friben",racine)
    bosquets.fabriquer(g)
    parc.allée(g,sol,carte)
    parc.chemins(g,sol)
    galeries.construire(g,sol)
    rives.construire(g,sol,carte)
    g.finir(point(-176.,4.,771.),32.,appuis=[bosquets.MAI])
