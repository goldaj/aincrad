"""Construction de Galey, château de grès et pont sur la faille."""
from stachion_galey_ouvrage import Fabrique, P
from stachion_galey_cour import construire_cour
from stachion_galey_logis import construire_logis
from stachion_galey_bain import construire_bain
from stachion_galey_festin import construire_festin
from stachion_galey_pont import construire_pont


def construire(racine, nom="GaleyStachion"):
    g=Fabrique(nom,"stachion",racine)
    construire_pont(g)
    construire_cour(g)
    construire_logis(g)
    construire_bain(g)
    construire_festin(g)
    g.finir(P(0.,12.,48.),230.)
