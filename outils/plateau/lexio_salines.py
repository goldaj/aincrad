"""L'étage du sel, des collines de Verdia à la grève de Volupta."""
from fabrique_blender import Fabrique, point
from relief_jeu import Relief
import lexio_salines_plan as plan
import lexio_salines_ouvrage as formes
import lexio_salines_tables as tables


def construire(racine,nom="SalinesLexio"):
    g=Fabrique(nom,"lexio",racine)
    sol=Relief(racine,"lexio")
    formes.fabriquer(g)
    tables.composer(g,sol)
    import lexio_salines_site as site
    chemin=site.conduite(g,sol)
    site.corniche(g,sol)
    site.débarcadères(g,sol)
    site.méridienne(g,sol)
    site.plage(g,sol)
    site.abords(g,sol,chemin)
    site.côte(g,sol)
    site.tours(g,sol)
    g.finir(point(2180.,plan.SEL,3303.),103.,appuis=[formes.OUTILS,formes.BANQUE])
