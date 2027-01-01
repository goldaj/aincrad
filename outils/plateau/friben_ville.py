"""Friben, quartier habité dans la pierre du 008."""
from friben_ville_atelier import Fabrique,V,NOM,BOUTIQUES,ORNEMENTS
from friben_ville_rocher import parois,pied,contreforts
from friben_ville_taverne import taverne
from friben_ville_sommet import terrasse
from friben_ville_escaliers import sols,tronc
from friben_ville_rues import enseignes


def construire(racine,nom=NOM):
    g=Fabrique(nom,"friben",racine)
    parois(g)
    pied(g)
    contreforts(g)
    sols(g)
    tronc(g)
    terrasse(g)
    enseignes(g)
    taverne(g)
    for cle in (BOUTIQUES,ORNEMENTS):
        for i,o in enumerate(g.lots[cle]):
            o.location=(4.*(i%4),-5.*(i//4),0.)
    g.finir(V(0.,31.,0.),61.)
