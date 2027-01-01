"""Le château aux flèches bleues et la porte sud du royaume."""

from fabrique_blender import Fabrique, point as p
from ensembles_blender import SCENES
from relief_jeu import Relief
from friben_chateau_plan import controle_plan
import friben_chateau_cour as cour
import friben_chateau_galeries as galeries
import friben_chateau_corps as corps
import friben_chateau_salle as salle
import friben_chateau_atelier as atelier
import friben_chateau_enceinte as enceinte
import friben_chateau_bassin as bassin


def construire(racine, nom="ChateauFriben", *, sol=None):
    relief = sol or Relief(racine, "friben")
    controle_plan(relief)
    SCENES[nom] = "friben"
    g = Fabrique(nom, "friben", racine)
    atelier.banque(g)
    enceinte.porte(g, relief)
    enceinte.courtines(g, relief)
    bassin.digue(g, relief)
    bassin.traversee(g, relief)
    corps.construire(g)
    salle.modeles(g)
    salle.nef(g)
    salle.galerie(g)
    galeries.construire(g)
    cour.construire(g, relief)
    cases = {}
    for cle in sorted(g.banques):
        for objet in g.lots[cle]:
            base = objet.name.removeprefix("Appuis")
            i = cases.setdefault(base, len(cases))
            objet.location = (536.0 + 23.0 * (i % 8), 433.0 - 25.0 * (i // 8), 0.0)
    g.finir(p(0.0, 49.0, -320.0), 508.0, appuis=atelier.APPUIS + cour.APPUIS)
