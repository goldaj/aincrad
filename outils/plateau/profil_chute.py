"""Profil d'une cascade en escalier, dans le plan de la pente en mètres."""
from math import isfinite
from typing import NamedTuple


class Jet(NamedTuple):
    origine: float
    haut: float
    bas: float
    largeur: float
    portee: float
    replat: float


def jets(hauteur,largeur,portee,gradins):
    """Les cotes partent du plan d'eau inférieur. Pour chaque vasque donner
    l'altitude, sa longueur et la largeur du déversoir rapportée à la source.
    Le jet amont touche la vasque avant sa lèvre, le dernier atteint le plan bas.
    """
    def positives(*mesures):
        if not all(isfinite(x) and x>0. for x in mesures):
            raise ValueError("Mesures de chute non positives ou non finies")

    positives(hauteur,largeur,portee)
    origine=0.
    section=largeur
    profil=[]
    for bas,replat,rapport in gradins:
        positives(bas,replat,rapport)
        if bas>=hauteur:
            raise ValueError("Le niveau des vasques doit descendre")
        profil.append(Jet(origine,hauteur,bas,section,replat*.654,replat))
        hauteur=bas
        origine+=replat
        section=largeur*rapport
    profil.append(Jet(origine,hauteur,0.,section,portee,0.))
    return profil
