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


# Les 16 cases de 10 m de part et d'autre du centre sont subdivisées en 32.
# Cette zone couvre le bâti, les champs et une partie des chemins de sortie.
DEMI_TERROIR = 160
PAS_TERROIR = 10 / 32


def triangle(grille, pas, x, z):
    """Diagonale commune à la tuile graphique et au HeightMapShape du premier plateau."""
    milieu = (grille.shape[0] - 1) * 0.5
    u, v = x / pas + milieu, z / pas + milieu
    if np.isscalar(u) and np.isscalar(v):
        i, j = min(int(u), grille.shape[0] - 2), min(int(v), grille.shape[0] - 2)
    else:
        i = np.clip(np.asarray(u).astype(int), 0, grille.shape[0] - 2)
        j = np.clip(np.asarray(v).astype(int), 0, grille.shape[0] - 2)
    a, b = u - i, v - j
    nord, est, sud, fond = grille[j, i], grille[j, i + 1], grille[j + 1, i], grille[j + 1, i + 1]
    gauche = nord + (est - nord) * a + (sud - nord) * b
    droite = fond + (sud - fond) * (1 - a) + (est - fond) * (1 - b)
    if np.isscalar(u) and np.isscalar(v):
        return float(gauche if a + b <= 1 else droite)
    return np.where(a + b <= 1, gauche, droite)


def hauteur_campagne(sol, pas, terroir, x, z):
    """Le terrain utilisé sur les deux côtés de la lisière doit être celui sous les pieds."""
    if np.isscalar(x) and np.isscalar(z):
        if max(abs(x), abs(z)) <= DEMI_TERROIR:
            return triangle(terroir, PAS_TERROIR, x, z)
        return triangle(sol, pas, x, z)
    fin = np.maximum(abs(x), abs(z)) <= DEMI_TERROIR
    a = triangle(sol, pas, x, z)
    if np.any(fin):
        a[fin] = triangle(terroir, PAS_TERROIR, x[fin], z[fin])
    return a
