"""Comparer couleur et contraste de zones correspondantes dans deux cadres.

Les mesures sont en niveaux de code sRGB sur 255. La luminance physique
dépend de l'écran. Les valeurs de cette revue ne permettent pas d'en déduire
l'éclairement, la qualité de l'image ou la conformité du décor.
"""

from argparse import ArgumentParser
from pathlib import Path
import numpy as np
from PIL import Image


def charger(chemin):
    with Image.open(chemin) as im:
        if im.mode not in ("RGB", "RGBA"):
            raise ValueError(f"{chemin.name} · image opaque RVB attendue")
        if im.mode == "RGBA" and im.getextrema()[3] != (255, 255):
            raise ValueError(f"{chemin.name} · image avec transparence")
        return np.asarray(im)[:, :, :3]


def mesurer(image, cadre, rectangle):
    """Coordonnées haute et gauche incluses, basse et droite exclues."""
    haut, large, _ = image.shape
    x, y, a, b = rectangle
    if not (0 <= x < a <= cadre[0] and 0 <= y < b <= cadre[1]):
        raise ValueError(f"Plage hors du cadre {rectangle}")
    facteur = np.tile(np.array([large, haut]) / cadre, 2)
    i, j, k, l = np.rint(facteur * rectangle).astype(int)
    if i == k or j == l:
        raise ValueError("Échantillon plus petit qu'un pixel")
    zone = image[j:l, i:k].reshape(-1, 3)
    mediane = np.median(zone, axis=0)
    ecart = np.std(zone @ np.array([0.2126, 0.7152, 0.0722]))
    return tuple(round(float(c)) for c in (*mediane, ecart))


def comparer(reference, capture, zones, cadre=(960, 540)):
    if not all(c > 0 for c in cadre):
        raise ValueError("Préciser les dimensions positives de la grille")
    a, b = charger(reference), charger(capture)
    for position in zones:
        if len(position) not in (5, 9):
            raise ValueError("Chaque zone exige un nom et quatre ou huit coordonnées")
        nom, *coords = position
        valeurs = [float(c) for c in coords]
        yield (nom, mesurer(a, cadre, valeurs[:4]), mesurer(b, cadre, valeurs[-4:]))


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("reference", type=Path)
    p.add_argument("capture", type=Path)
    p.add_argument(
        "--cadre", type=int, nargs=2, default=(960, 540), help="grille de lecture commune en largeur et hauteur"
    )
    p.add_argument(
        "--zone",
        action="append",
        nargs="+",
        required=True,
        help="nom x0 y0 x1 y1, puis les quatre coordonnées en jeu si le détail est décalé",
    )
    args = p.parse_args()
    print("Zone · référence (R V B σ) · jeu (R V B σ)")
    for nom, source, resultat in comparer(args.reference, args.capture, args.zone, args.cadre):
        print(f"{nom} · {source} · {resultat}")
