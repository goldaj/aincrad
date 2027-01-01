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
