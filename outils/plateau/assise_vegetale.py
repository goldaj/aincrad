"""Appui d'un modèle à racines étalées sur un relief triangulé, en mètres."""
from math import cos,isfinite,sin,tau


def assise(terrain,x,z,profil,echelle=1.,marge=.032,rayons=24):
    """Cote maximale du pivot pour enfouir les anneaux bas du modèle.

    terrain(x,z) donne la hauteur de la surface. Le profil contient les
    couples (rayon, hauteur locale du dessous de la racine). Le point le
    plus bas peut être en travers du chemin, surtout près d'un lacet.
    L'échantillonnage circulaire rend la pose indépendante de la rotation.
    """
    if not profil or rayons<4 or echelle<=0. or marge<0.:
        raise ValueError("Gabarit de plantation incomplet")
    cote=terrain(x,z)
    if not isfinite(cote): raise ValueError("Surface absente au pied")
    for r,h in profil:
        if r<0. or not isfinite(r+h): raise ValueError("Profil de racine invalide")
        for j in range(rayons):
            phi=tau*j/rayons
            y=terrain(x+echelle*r*cos(phi),z+echelle*r*sin(phi))
            if not isfinite(y): raise ValueError("Surface absente sous la souche")
            cote=min(cote,y-echelle*h)
    return cote-marge
