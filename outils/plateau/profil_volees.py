"""Profil commun aux marches, paliers, coupes et essais de marche.

La ligne passe au milieu des paliers, mais chaque rampe commence et finit
à leur bord. Le giron est compté dans le plan horizontal, en mètres.
"""
from math import hypot, isfinite
from typing import NamedTuple


class Volee(NamedTuple):
    debut: tuple
    fin: tuple
    marches: int
    largeur: float

    def coupe(self):
        (x,h,z),(u,k,v) = self.debut,self.fin
        return [h,k,x,z,u,v,self.largeur] if h < k else [k,h,u,v,x,z,self.largeur]


def profil(debut, fin, marches, largeur, repos=0.):
    """Répartir exactement les marches entre deux cotes et des repos plans.

    marches peut être un entier ou une suite d'effectifs par volée.
    Le premier et le dernier point sont déjà au bord de leurs paliers.
    """
    x,y,z = debut
    u,h,v = fin
    effectifs = (marches,) if isinstance(marches, int) else tuple(marches)
    if not effectifs or any(type(n) is not int or n < 1 for n in effectifs):
        raise ValueError("Nombre de marches incorrect")
    if min(largeur, abs(h-y)) <= 0. or repos < 0. or not all(map(isfinite,(*debut,*fin,largeur,repos))):
        raise ValueError("Largeur, altitude ou palier invalide")
    distance = hypot(u-x, v-z)
    total = sum(effectifs)
    giron = (distance-repos*(len(effectifs)-1))/total
    levee = (h-y)/total
    if giron <= 0:
        raise ValueError("Pas de place pour les marches")

    def point(rang, pauses):
        t = (rang*giron+pauses*repos)/distance
        return (round(x+(u-x)*t,6), round(y+levee*rang,6), round(z+(v-z)*t,6))

    resultat = []
    rang = 0
    for i, n in enumerate(effectifs):
        a,b = point(rang,i), point(rang+n,i)
        resultat.append(Volee(a,b,n,largeur))
        rang += n
    return resultat


def points(volees):
    """Sommets du parcours, sans doubler une arête de contact."""
    chemin = []
    for volee in volees:
        if not chemin or chemin[-1] != volee.debut:
            chemin.append(volee.debut)
        chemin.append(volee.fin)
    return chemin
