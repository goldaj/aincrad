"""Détecter les triangles qui empiètent sur un passage du décor, à chaque niveau de détail.

Repère local de la banque GLB, mètres, Y vers le haut. La hauteur est un
intervalle de cotes locales. Chaque tronçon couvre aussi un demi-gabarit
en avant et en arrière, afin de contrôler les angles du chemin.
"""

from argparse import ArgumentParser
from pathlib import Path
from math import hypot, isfinite
from itertools import pairwise

import numpy as np

from surfaces import surfaces


def traverses(p, faces, debut, fin, marge, hauteur):
    """Intersection triangle / boîte orientée par les treize axes séparateurs."""
    x0, z0 = debut
    x1, z1 = fin
    bas, haut = hauteur
    dx, dz = x1 - x0, z1 - z0
    d = hypot(dx, dz)
    if d < 1.0e-6:
        raise ValueError("Deux étapes coïncident")
    # Dans l'axe du passage, demi-extensions en longueur, hauteur et largeur.
    taille = np.array([0.5 * d + marge, 0.5 * (haut - bas), marge])
    r = np.array([[dx / d, 0, -dz / d], [0, 1, 0], [dz / d, 0, dx / d]])
    pts = (p - 0.5 * np.array([x0 + x1, bas + haut, z0 + z1])) @ r
    # Retenir aussi une face qui recouvre toute la section sans sommet intérieur.
    masque = np.ones(len(faces), bool)
    for k, b in enumerate(taille):
        v = pts[:, k]
        masque &= ~(((v > b)[faces]).all(axis=1) | ((v < -b)[faces]).all(axis=1))
    candidats = np.flatnonzero(masque)
    if not len(candidats):
        return candidats
    tri = pts[faces[candidats]]
    aretes = np.roll(tri, -1, axis=1) - tri
    ok = np.ones(len(tri), bool)

    def ecarter(axe):
        extension = np.abs(axe) @ taille
        proj = np.einsum("ijk,ik->ij", tri, axe)
        ok[:] &= (proj.max(axis=1) >= -extension) & (proj.min(axis=1) <= extension)

    ecarter(np.cross(aretes[:, 0], aretes[:, 1]))
    for vecteur in np.eye(3):
        for i in range(3):
            ecarter(np.cross(aretes[:, i], vecteur))
    return candidats[ok]


def inspecter(fichier, modele, etapes, marge, hauteur):
    if (
        len(etapes) < 2
        or not modele
        or marge <= 0
        or hauteur[0] >= hauteur[1]
        or not np.isfinite(etapes).all()
        or not all(map(isfinite, (*hauteur, marge)))
    ):
        raise ValueError("Indiquer au moins deux étapes et un gabarit valide")
    trouve = False
    libre = True
    for nom, p, t, uv in surfaces(fichier, modele):
        trouve = True
        for i, (debut, fin) in enumerate(pairwise(etapes), 1):
            ids = traverses(p, t, debut, fin, marge, hauteur)
            texte = f"{nom} · tronçon {i} · {len(ids)} triangles"
            if len(ids):
                libre = False
                j = ids[0]
                texte += f" · premier {j}, matière {uv[t[j, 0]]:g} · sommets {p[t[j]].round(3).tolist()}"
            print(texte)
    if not trouve:
        raise ValueError(f"{modele!r} absent de {fichier.name}")
    return libre


if __name__ == "__main__":
    a = ArgumentParser(description=__doc__)
    a.add_argument("glb", type=Path)
    a.add_argument("modele", help="Début du nom, par exemple Cypres_ pour les trois distances")
    a.add_argument("--etape", action="append", type=float, nargs=2, metavar=("X", "Z"), required=True)
    a.add_argument("--marge", type=float, required=True, help="Demi-largeur, en mètres")
    a.add_argument("--hauteur", type=float, nargs=2, metavar=("BAS", "HAUT"), required=True)
    args = a.parse_args()
    try:
        libre = inspecter(args.glb, args.modele, args.etape, args.marge, args.hauteur)
    except (OSError, ValueError) as err:
        a.error(str(err))
    raise SystemExit(0 if libre else 1)
