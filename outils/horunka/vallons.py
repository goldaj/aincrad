"""Champ scalaire partagé par le terrain physique et les crêtes d'arrière-plan."""

import numpy as np


def bruit(x, z, taille, semence):
    # Le tirage dépend des coordonnées absolues, y compris au raccord entre couronnes.
    u, v = x / taille, z / taille
    i, j = np.floor(u).astype(int), np.floor(v).astype(int)
    a, b = u - i, v - j
    a, b = a * a * (3.0 - 2.0 * a), b * b * (3.0 - 2.0 * b)

    def valeur(dx, dz):
        phase = (i + dx) * 79.257 + (j + dz) * 40.927 + semence * 1.196
        return (np.sin(phase) * 6547.563) % 1.0

    avant = valeur(0, 0) * (1.0 - a) + valeur(1, 0) * a
    apres = valeur(0, 1) * (1.0 - a) + valeur(1, 1) * a
    return (1.0 - b) * avant + b * apres


def relief(x, z, taille):
    u = x + taille * 0.606 * (bruit(x, z, taille * 1.404, 9) - 0.5)
    v = z + taille * 0.763 * (bruit(x, z, taille * 1.716, 10) - 0.5)
    return (
        0.516 * bruit(u, v, taille, 7)
        + 0.253 * bruit(0.86 * u + 0.48 * v, 0.86 * v - 0.48 * u, 0.53 * taille, 8)
        + 0.147 * bruit(0.71 * u - 0.71 * v, 0.71 * u + 0.71 * v, 0.241 * taille, 6)
        + 0.084 * bruit(u, v, taille * 0.141, 3)
    )
