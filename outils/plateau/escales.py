"""Cotes communes aux bancs de pierre, à l'eau et aux scènes aériennes.

Positions en mètres de l'atlas (est, sud). Le troisième nombre d'une
terrasse est sa cote de marche. Ce sont des implantations du projet.
"""
import math

TABLES = {
    #                              X       Z       Y     rx    rz    flèche   déport de la pointe
    "Sources":                (-3682., 1820.,  61.72, 98., 84.,     38.,  -19.),
    "Astronome":              (-3200., 1694.,  55.36, 57., 49.,     32.,   15.),
    "Verger":                 (-3912., 2086.,  64.15, 64., 53.,     29.,  -11.),
}
AIGUILLES = [(-3490,1977,35),(-3387,2028,19),(-3335,2037,12),(-3638,1942,15),(-3255,2082,9)]
BASSIN = (-3682.,1912.35,39.,23.4,1.63,.19,-.22)
# Les deux plans se recouvrent. La crique historique conserve son accès sud.
ANSE_SOURCES = (-3694.,1908.,89.,21.4,BASSIN[4],.24,-.51)

# Indice du cours, numéro du segment, part de l'abscisse, part du dénivelé
# franchi par la cascade, largeur de son rideau central.
SAUTS = {
    "Lac": (1,1,.492,.805,19.7),
    "Ravin": (0,3,.54,.779,11.46),
}


def denivele(index,segment):
    for k,j,pos,part,_ in SAUTS.values():
        if k==index and j==segment:
            return pos,part
    return None


def profil(cours,metres,nom):
    """Le saut brut de la grille reste masqué derrière la chute en volume."""
    i,j,centre,part,largeur = SAUTS[nom]
    x,z,y = cours[i][j]
    u,v,h = cours[i][j+1]
    x0,z0,x1,z1 = map(metres,(x,z,u,v))
    l = math.hypot(x1-x0,z1-z0)
    a = math.atan2(-(x1-x0),z1-z0)
    haut = y + (h-y)*(1-part)*(centre-4.9/l)
    bas = y + (h-y)*((1-part)*(centre+6.6/l)+part)
    cx = x0+centre*(x1-x0)
    cz = z0+centre*(z1-z0)
    return cx+4.9*math.sin(a),cz-4.9*math.cos(a),haut,bas,a,largeur
