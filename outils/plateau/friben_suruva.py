"""Suruva, capitale de la forêt intérieure."""
from ensembles_blender import SCENES
from fabrique_blender import Fabrique,ROOT,point
from friben_suruva_plan import NOM,FACADES,OMBRES,lire
import friben_suruva_rues as rues
import friben_suruva_place as place
import friben_suruva_beffroi as beffroi
import friben_suruva_halle as halle


def construire(racine,nom=NOM):
    SCENES[nom]="friben"
    g=Fabrique(nom,"friben",racine)
    carte,emp=lire(ROOT)
    rues.poser(g,carte,emp)
    place.construire(g,carte)
    beffroi.construire(g)
    halle.construire(g)
    table={}
    for cle in sorted(g.banques):
        for o in g.lots[cle]:
            base=o.name.removeprefix("Appuis").removeprefix("Proche")
            i=table.setdefault(base,len(table))
            o.location=(21.*(i%8),-17.*(i//8),0.)
    g.finir(point(0.,19.,1700.),142.,appuis=[FACADES,OMBRES])
