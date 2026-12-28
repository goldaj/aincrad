"""Petite sente de la corniche, de la route haute à la lèvre de Dalhari.

Dessin du projet en mètres du jeu. Les axes et l'escarpement V2 sont inchangés.
"""
from functools import cache

import numpy as np

# Pied sur le tronçon sortie, puis deux courbes entre les arbres adultes.
PASSAGE = (
    (1760.442,-1969.505), (1761.3,-1962.6), (1765.5,-1950.7), (1770.7,-1943.3),
    (1780.2,-1931.8), (1785.5,-1928.3), (1794.6,-1924.), (1801.1,-1921.5),
    (1812.9,-1919.3), (1822.6,-1915.5), (1832.8,-1908.3), (1844.7,-1894.8),
    (1857.8,-1878.4), (1860.7,-1873.), (1864.,-1864.3), (1870.5,-1854.1),
    (1875.1,-1846.3), (1879.8,-1834.8), (1885.3,-1827.7), (1893.7,-1822.9),
    (1902.5,-1818.3), (1905.4,-1813.), (1906.1,-1805.9), (1906.7,-1798.8),
    (1907.2,-1791.7), (1907.5,-1780.5),
)
# Centre du quatrième encart de l'image des accès, dans le repère du jeu.
CENTRE = (1834., -1875.)


@cache
def sente():
    """Arrondir les raccords par deux subdivisions de Chaikin, départ et arrivée fixes."""
    pts = np.array(PASSAGE)
    for _ in range(2):
        a,b = pts[:-1],pts[1:]
        quart = np.stack((a*.75+b*.25, a*.25+b*.75), axis=1)
        pts = np.vstack((pts[0],quart.reshape(-1,2),pts[-1]))
    return tuple(tuple(ligne) for ligne in np.round(pts,3).tolist())


def distance(x, z):
    """Distance en plan à la ligne lissée, pour les réservations et les contrôles."""
    ecart = np.full(np.broadcast(x,z).shape, np.inf)
    for (u,v),(s,t) in zip(sente(),sente()[1:]):
        p,q = x-u,z-v
        a,b = s-u,t-v
        k = np.clip((p*a+q*b)/(a*a+b*b),0.,1.)
        np.minimum(ecart, (p-a*k)**2+(q-b*k)**2, out=ecart)
    return np.sqrt(ecart)


def epaulement(x,z,h):
    """Épaulement arrondi au sortir du bois. Préserver le pied du front de pierre."""
    u,v = x-1907.5,z+1782.5
    # Une rampe plus longue côté bois. La pente méridionale retrouve
    # le sol avant les grosses plaques existantes de la lèvre.
    r = np.hypot((u-.086*v)/33.2,v/np.where(v<0.,45.,23.25))
    cote = 27.81 + .029*u + .061*v
    poids = 1.-np.clip((r-.071)/.929,0.,1.)
    return (h + (cote-h)*poids**2*(3.-2.*poids)).astype(h.dtype, copy=False)
