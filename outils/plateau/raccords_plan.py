"""Aplombs des éditions actives, en mètres est/sud dans chacun des deux plans."""
from math import dist, hypot


def edition(numero):
    """Le dessin de 058-v1 est une archive aux mêmes aplombs que le 058 retenu."""
    return f"{numero:03d}-v{2 if numero in (1, 58) else 1}"


def verifier_liaison(bas, haut):
    """Du 002 au 100. Le 001, antérieur à ces descripteurs, part du colimaçon.

    Le changement de repère est porté par l'entrée du disque supérieur.
    Toujours comparer du bas vers le haut, y compris pour le trajet retour.
    Les hauteurs des deux plateaux ont des zéros distincts.
    """
    n = bas["etage"]
    sortie = bas["raccords"]["sortie"]
    entree = haut["raccords"]["entree"]
    if (haut["etage"] != n + 1 or sortie["vers_etage"] != n + 1 or entree["depuis_etage"] != n
            or bas["edition"] != edition(n) or haut["edition"] != edition(n + 1)):
        raise ValueError(f"Éditions ou étages non raccordés · {bas['edition']} et {haut['edition']}")

    (a, b), (c, d) = entree.get("depuis_plan_precedent", ((1, 0), (0, 1)))
    # Deux lignes orthonormées, orientation conservée. Le déterminant seul
    # admettrait une déformation ou deux changements d'échelle inverses.
    if not (abs(hypot(a, b) - 1) <= 1e-8 and abs(hypot(c, d) - 1) <= 1e-8
            and abs(a*c + b*d) <= 1e-8 and abs(a*d - b*c - 1) <= 1e-8):
        raise ValueError(f"Rotation du plan incorrecte · {n:03} vers {n+1:03}")
    x, y = sortie["aplomb_m"]
    if not dist((a*x+b*y, c*x+d*y), entree["aplomb_m"]) <= 0.001:
        raise ValueError(f"Aplomb en défaut · {n:03} vers {n+1:03}")
