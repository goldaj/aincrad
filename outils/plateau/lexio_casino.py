"""Le Grand Casino de Volupta, pavillon public et cour de service."""
from lexio_casino_ouvrage import Fabrique, P, disque_lexio
from lexio_casino_arcades import arcades
from lexio_casino_cour import aile,dessous,magasin,ecurie,cour
from lexio_casino_bains import hotel,eau_chaude
from lexio_casino_palais import hauteur,facade,parvis
from lexio_casino_hall import escalier, octogone, salons


def construire(racine,nom="CasinoLexio",disque=None):
    sol=disque_lexio(disque or racine/"jeu/monde")
    g=Fabrique(nom,"lexio",racine)
    escalier(g)
    octogone(g)
    salons(g)
    hotel(g)
    eau_chaude(g)
    hauteur(g)
    facade(g)
    parvis(g)
    arcades(g)
    cour(g,sol)
    ecurie(g,sol)
    aile(g)
    magasin(g)
    dessous(g)
    g.finir(P(825.,18.,3538.),137.)
