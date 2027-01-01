"""Les quatre trouées des pierres mouvantes et le palais de Harin."""

from fabrique_blender import Fabrique, point
from ensembles_blender import SCENES
from relief_jeu import Relief
from lexio_harin_plan import axes, CENTRE
from lexio_harin_sentiers import chemins, PIERRES, RAMURES
from lexio_harin_sylve import foret, iles
import lexio_harin_palais


def construire(racine, nom="HarinLexio", *, sol=None):
    SCENES[nom] = "lexio"
    g = Fabrique(nom, "lexio", racine)
    plans = axes(sol or Relief(racine, "lexio"))
    haltes = list(chemins(g, plans))
    foret(g, plans)
    iles(g, haltes)
    lexio_harin_palais.construire(g, plans)
    table = {}
    for cle in sorted(g.banques):
        for o in g.lots[cle]:
            base = o.name.removeprefix("Appuis")
            i = table.setdefault(base, len(table))
            o.location = (38.0 * (i % 8) - 285.0, -45.0 * (i // 8) - 248.0, 0.0)
    g.finir(point(CENTRE[0], 26.0, CENTRE[1]), 160.0, appuis=[PIERRES, RAMURES])
