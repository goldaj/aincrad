"""Ancrer des modèles répétés sur le relief déjà triangulé du jeu.

Le nu de pose est à y=0 dans le modèle. Une fondation le prolonge sous la
terre. La partie qui peut disparaître dans la pente est cotée séparément.
"""
from math import ceil, cos, sin, isfinite
from typing import NamedTuple


class Appui(NamedTuple):
    y: float
    bas: float
    haut: float
    sondes: int


def assise_sol(hauteur, x, z, angle, largeur, epaisseur, *, fondation,
               enfouissement, pas=2., recouvrement=.03):
    """Renvoyer le niveau choisi ou None si la fondation serait à découvert.

    La cote cible est celle du milieu. Elle reste entre la cote la plus
    haute diminuée du maximum enterrable et la plus basse augmentée de la
    fondation utile. Ne jamais corriger les altitudes du terrain pour y arriver.
    La boîte contient le soubassement, sans le débord de la couverture.
    """
    if not all(map(isfinite,(x,z,angle,largeur,epaisseur,pas,fondation,enfouissement,recouvrement))):
        raise ValueError("Sonde de terrain non finie")
    if min(largeur,epaisseur,pas)<=0. or min(enfouissement,recouvrement)<0. or fondation<recouvrement:
        raise ValueError("Cotes d'appui incompatibles")
    c,s=cos(angle),sin(angle)
    n,m=ceil(largeur/pas),ceil(epaisseur/pas)
    centre=haut=bas=hauteur(x,z)
    if not isfinite(centre): raise ValueError("Sol non fini au centre")
    compte=1
    for i in range(n+1):
        a=(i/n-.5)*largeur
        for j in range(m+1):
            if 2*i==n and 2*j==m: continue
            b=(j/m-.5)*epaisseur
            h=hauteur(x+c*a-s*b,z+s*a+c*b)
            if not isfinite(h): raise ValueError("Sol non fini sous la fondation")
            compte+=1
            bas,haut=min(bas,h),max(haut,h)
            if haut-bas>fondation+enfouissement-recouvrement+1.e-8: return None
    y=max(haut-enfouissement,min(centre,bas+fondation-recouvrement))
    return Appui(y,bas,haut,compte)
