"""Découpe des deux triangles de la maille contre le joint du pourtour 002."""

from math import atan2, cos, floor, sin
from tranche_002 import CENTRE, COTES, JOINT, PAS

GARDE = JOINT - 3.2
CONTOUR = [
    [
        round(CENTRE[0] + GARDE * cos(i * PAS), 6),
        round(CENTRE[1] + GARDE * sin(i * PAS), 6),
    ]
    for i in range(COTES)
]
APOTHEME = JOINT * cos(0.5 * PAS)
INTERIEUR = GARDE * cos(0.5 * PAS)
NORMALES = [(cos((i + 0.5) * PAS), sin((i + 0.5) * PAS)) for i in range(COTES)]


def contient(x, z):
    u, v = x - CENTRE[0], z - CENTRE[1]
    d = u * u + v * v
    if d < INTERIEUR**2:
        return True
    if d > GARDE**2:
        return False
    a, b = NORMALES[floor(atan2(v, u) / PAS)]
    return a * u + b * v <= INTERIEUR


def cellules(colonnes, z, fin):
    """Ne découper que les mailles de 5 m ou moins qui touchent le bord."""
    import numpy as np

    dx = colonnes - CENTRE[0]
    dz = z - CENTRE[1]
    e = fin - CENTRE[1]
    loin = np.maximum(dx[1:] ** 2, dx[:-1] ** 2) + max(dz * dz, e * e)
    pres = np.maximum(np.maximum(-dx[1:], dx[:-1]), 0.0) ** 2 + max(0.0, dz, -e) ** 2
    return np.flatnonzero(pres < JOINT**2), loin >= APOTHEME**2


def decouper(triangle):
    """Intersection convexe de la face XZ et des arêtes proches du disque.

    Conserver la diagonale de la grille, la cote et les deux coordonnées
    de texture aux points d'intersection. Les arêtes communes se calculent
    toujours du point intérieur au point extérieur, dans les deux sens.
    """
    poly = list(triangle)
    u = poly[0][0] - CENTRE[0]
    v = poly[0][1] - CENTRE[1]
    i = floor(atan2(v, u) / PAS)
    # La diagonale de 7,08 m est plus courte qu'un côté de 20,43 m.
    for j in (i, i + 1, i - 1):
        a, b = NORMALES[j % COTES]

        def marge(p):
            return APOTHEME - a * (p[0] - CENTRE[0]) - b * (p[1] - CENTRE[1])

        sortie = []
        p = poly[-1]
        d = marge(p)
        for q in poly:
            e = marge(q)
            if (d >= 0) != (e >= 0):
                r, s, t = (p, q, d / (d - e)) if d >= 0 else (q, p, e / (e - d))
                sortie.append(tuple(x + (y - x) * t for x, y in zip(r, s)))
            if e >= 0:
                sortie.append(q)
            p, d = q, e
        poly = sortie
        if len(poly) < 3:
            return []
    # Les sommets cardinaux appartiennent aux deux demi-plans voisins.
    # Déployer l'éventail depuis le point le plus intérieur pour ne jamais
    # former un triangle avec trois points presque alignés sur le bord.
    poly = [
        p
        for i, p in enumerate(poly)
        if abs(p[0] - poly[i - 1][0]) + abs(p[1] - poly[i - 1][1]) > 1.0e-7
    ]
    if len(poly) < 3:
        return []
    k = min(
        range(len(poly)),
        key=lambda i: (poly[i][0] - CENTRE[0]) ** 2 + (poly[i][1] - CENTRE[1]) ** 2,
    )
    poly = poly[k:] + poly[:k]
    return [(poly[0], poly[j], poly[j + 1]) for j in range(1, len(poly) - 1)]
