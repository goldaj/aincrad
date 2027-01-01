"""Les deux chemins de lecteurs et la halte de l'anneau."""
from ensembles_blender import SCENES
from fabrique_blender import Fabrique,ROOT,point
from friben_orients_plan import NOM,lire
import friben_orients_tronc as tronc
import friben_orients_chenes as chenes
import friben_orients_planches as planches


def construire(racine,nom=NOM,monde=None):
    SCENES[nom]="friben"
    carte,empreintes,sol=lire(ROOT,monde or racine/"jeu/monde")
    g=Fabrique(nom,"friben",racine)
    tronc.construire(g,sol)
    planches.construire(g,sol)
    chenes.construire(g,sol,empreintes[26])
    g.finir(point(3690.,39.,1230.),98.)
