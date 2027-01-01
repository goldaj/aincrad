"""Comparer une cote de plan, le dessus visible et l'appui dans le GLB livré.

Les noms des deux surfaces et les coordonnées viennent de la fiche du lieu.
Convient aux volumes fixes dans le repère du jeu. Les modèles répétés ont
besoin de leur matrice de pose et ne sont pas inclus dans ce contrôle.
"""
from math import isfinite

from cadrage import impacts


class Aplomb:
    """Rayon vertical, Y vers le haut, distances en mètres."""
    def __init__(self,x,y,z):
        self.oeil=x,y,z

    @staticmethod
    def rayon(_u,_v):
        return 0.,-1.,0.


def dessus(fichier,surface,sonde,*,normale_min=None):
    """Tester la première face, sans jamais traverser une pente refusée."""
    if normale_min is not None and not 0. <= normale_min <= 1.:
        raise ValueError("Seuil de normale verticale hors de [0, 1]")
    touches,=impacts(sonde,fichier,(0.,0.,0.),[(.5,.5)],surface,normale_y=normale_min is not None)
    if not touches:
        raise ValueError(f"{fichier.stem} · {surface} manque sous {sonde.oeil}")
    if normale_min is not None and touches[0][5]<normale_min:
        raise ValueError(f"{fichier.stem} · {surface} sous {sonde.oeil} · normale Y {touches[0][5]:.3f} < {normale_min}")
    return touches[0][4][1]


def confronter(fichier,decor,appui,cotes,*,tolerance=.052):
    """La première face rencontrée par le rayon doit porter les pieds."""
    ecarts=[]
    for x,y,z in cotes:
        if not all(map(isfinite,(x,y,z,tolerance))) or tolerance<=0:
            raise ValueError("Coordonnées ou tolérance de pose invalides")
        sonde=Aplomb(x,y,z)
        vue=dessus(fichier,decor,sonde)
        sol=dessus(fichier,appui,sonde)
        if abs(sol-vue)>tolerance:
            raise ValueError(f"{fichier.stem} · ({x:.3f}, {z:.3f}) · décor {vue:.3f}, appui {sol:.3f}")
        ecarts.append(abs(sol-vue))
    if not ecarts:raise ValueError("Aucune sonde de pose")
    return max(ecarts)
