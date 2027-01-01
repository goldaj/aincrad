"""Construire les emprises d'eau par secteur, à partir du relief triangulé."""

import numpy as np


def aval(polygone, source, direction):
    """Couper une emprise convexe à l'aplomb du dernier bord de la vasque."""
    origine = np.asarray(source, dtype=float)
    v = np.asarray(direction, dtype=float)
    if not np.isfinite(v).all() or np.linalg.norm(v) < 1e-8:
        raise ValueError("Direction du courant nulle")
    coins = np.asarray(polygone, dtype=float)
    distances = (coins-origine) @ v
    sortie = []
    for i, d in enumerate(distances):
        autre = distances[i-1]
        if d*autre < 0:
            sortie.append(coins[i-1]+autre/(autre-d)*(coins[i]-coins[i-1]))
        if d >= 0:
            sortie.append(coins[i])
    return np.asarray(sortie).reshape(-1, 2)


def emprise(tuile, niveau, rayon, amont=None):
    """Encadrer tous les triangles humides, y compris les faces coupées en rive.

    Le maillage du terrain masque les portions au-dessus de l'eau. Garder les
    bords exacts de la tuile évite de doubler le reflet aux coutures. La coupe
    extérieure du disque reste sèche.
    """
    pts = tuile.xyz
    bas = pts[:, 1] < niveau
    if not bas.any():
        return []
    bas &= np.sum(tuile.q**2, axis=1) < rayon*rayon
    if not bas.any():
        return []
    faces = tuile.faces.reshape(-1, 3)
    humides = faces[bas[faces].any(axis=1)]
    if not len(humides):
        return []
    points = tuile.q[humides.ravel()]
    a, b = points.min(axis=0)
    c, d = points.max(axis=0)
    if a == c or b == d:
        return []
    polygone = np.array([[a,b],[c,b],[c,d],[a,d]])
    if amont is not None:
        polygone = aval(polygone, *amont)
    if len(polygone) < 3:
        return []
    return np.round(polygone, 5).tolist()


def eloignement(hauteur, centre, largeur, cote, *, pixels=512, saturation=240.):
    """Distance en plan à la terre émergée, encodée en R8 linéaire.

    Lire exactement les triangles du jeu au centre du texel (est, sud).
    Écarter les flaques sans communication avec le centre du lac.
    """
    from scipy.ndimage import distance_transform_edt, label

    if min(largeur, saturation) <= 0 or pixels < 4:
        raise ValueError("Échelle de rive invalide")
    pas = largeur/pixels
    axe = [(i+.5-pixels*.5)*pas for i in range(pixels)]
    x, z = centre
    y = np.fromiter((hauteur(x+u, z+v) for v in axe for u in axe), float).reshape(pixels, pixels)
    if not np.isfinite(y).all():
        raise ValueError("Trou dans le champ de hauteur")
    bassins, _ = label(y < cote)
    eau = bassins[pixels//2, pixels//2]
    if not eau or not (bassins == 0).any():
        raise ValueError("Le centre et une rive sont requis")
    distance = distance_transform_edt(bassins == eau)*pas
    return np.rint(np.minimum(distance/saturation, 1.)*255.).astype("u1")
