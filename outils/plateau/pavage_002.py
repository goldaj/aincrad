"""Champ de distance du 002. Un texel par demi-mètre, interpolation bilinéaire.

Les tuiles vides partagent le même blanc. Les voisines en mémoire ne sont
pas nécessairement voisines sur le plateau. Un texel des quatre côtés,
coins compris, vient donc du vrai voisin avant déplacement dans la texture.
"""

from math import ceil, sqrt
from struct import Struct
import zlib

ENTETE = Struct("<4siiIIIII")
VERSION = b"CV02"
COTE = 64
PAS = COTE + 2


def _nombre(n):
    return (n + COTE - 1) // COTE


def emballer(x, z, brut):
    import numpy as np

    h, w = brut.shape
    lignes, colonnes = _nombre(h), _nombre(w)
    source = np.pad(
        brut, ((1, lignes * COTE - h + 1), (1, colonnes * COTE - w + 1)), mode="edge"
    )
    index = np.zeros((lignes, colonnes), dtype=np.int32)
    actifs = []
    for j in range(lignes):
        for i in range(colonnes):
            a, b = j * COTE, i * COTE
            tuile = source[a : a + PAS, b : b + PAS]
            if tuile.min() == 255:
                continue
            actifs.append(tuile)
            index[j, i] = len(actifs)
    nx = ceil(sqrt(len(actifs) + 1))
    ny = (len(actifs) + nx) // nx
    if max(nx, ny) * PAS > 8192:
        raise ValueError("Trop de tuiles actives pour la texture du plateau")
    surface = np.full((ny * PAS, nx * PAS), 255, dtype="u1")
    for n, tuile in enumerate(actifs, 1):
        a, b = (n // nx) * PAS, (n % nx) * PAS
        surface[a : a + PAS, b : b + PAS] = tuile
    cles = np.stack((index % nx, index // nx), axis=2).astype("u1")
    entete = ENTETE.pack(VERSION, x, z, w, h, COTE, nx, ny)
    donnees = entete + cles.tobytes() + zlib.compress(surface.tobytes())
    carte = Plan(donnees)
    carte.verifier(brut)
    return donnees


class Plan:
    def __init__(self, donnees):
        version, self.x, self.z, self.w, self.h, cote, nx, ny = ENTETE.unpack_from(
            donnees
        )
        if (
            version != VERSION
            or cote != COTE
            or min(self.w, self.h, nx, ny) < 1
            or max(nx, ny) * PAS > 8192
        ):
            raise ValueError("En-tête du champ de distances invalide")
        self.colonnes, self.lignes = _nombre(self.w), _nombre(self.h)
        debut = ENTETE.size + 2 * self.colonnes * self.lignes
        self.cles = donnees[ENTETE.size : debut]
        self.largeur, self.hauteur = nx * PAS, ny * PAS
        self.pixels = zlib.decompress(donnees[debut:])
        if (
            len(self.pixels) != self.largeur * self.hauteur
            or max(self.cles[::2]) >= nx
            or max(self.cles[1::2]) >= ny
        ):
            raise ValueError("Adresse ou taille de tuile hors texture")

    def adresse(self, i, j):
        n = (j * self.colonnes + i) * 2
        return self.cles[n] * PAS, self.cles[n + 1] * PAS

    def valeur(self, i, j):
        if not (0 <= i < self.w and 0 <= j < self.h):
            raise ValueError("Lecture hors du champ de distances")
        x, z = self.adresse(i // COTE, j // COTE)
        return self.pixels[(z + 1 + j % COTE) * self.largeur + x + 1 + i % COTE]

    def verifier(self, brut):
        """Comparer aussi les échantillons de filtrage en limite de tuile."""
        import numpy as np

        tableau = np.frombuffer(self.pixels, dtype="u1").reshape(
            self.hauteur, self.largeur
        )
        if brut.shape != (self.h, self.w):
            raise ValueError("Dimensions différentes entre le champ et les tuiles")
        for j in range(self.lignes):
            for i in range(self.colonnes):
                x, z = self.adresse(i, j)
                a, b = max(0, i * COTE - 1), max(0, j * COTE - 1)
                u, v = min(self.w, (i + 1) * COTE + 1), min(self.h, (j + 1) * COTE + 1)
                x += int(i == 0)
                z += int(j == 0)
                if not np.array_equal(
                    tableau[z : z + v - b, x : x + u - a], brut[b:v, a:u]
                ):
                    raise ValueError(f"Champ de distances altéré dans la tuile {i},{j}")
