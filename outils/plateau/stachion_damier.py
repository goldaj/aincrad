"""Les marches des lampistes et l'avant-cour de l'auberge blanche de Stachion."""
from fabrique_blender import Fabrique, point as P
from stachion_damier_marches import sechoir,gradation,officine
from stachion_damier_blanche import blanche


def construire(racine,nom="DamierStachion"):
    g=Fabrique(nom,"stachion",racine)
    blanche(g)
    sechoir(g)
    officine(g)
    gradation(g)
    g.finir(P(2211.,16.,-2350.),196.)
