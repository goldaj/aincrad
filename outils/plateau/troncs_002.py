"""Les fûts de forêt et les taillis sont des troncs de cône verticaux.

Le huitième nombre d’une pose de Bosquet est le nombre de pans de sa coque.
Les autres poses ont déjà leurs appuis propres, éditables dans les scènes.
Les surfaces sont engendrées dans le même ordre de repère que Lot.fut,
sans charger des normales et des UV destinés à des objets invisibles.
"""

from math import cos, sin, tau
from struct import Struct


def _patron(n):
    cercle = [(sin(tau * i / n), cos(tau * i / n)) for i in range(n)]
    faces = []
    for i in range(n):
        j = (i + 1) % n
        # Sens Godot. Bord bas i,j et bord haut j,i.
        faces.extend(((i, j + n, j), (i, i + n, j + n)))
    for i in range(1, n - 1):
        faces.extend(((0, i, i + 1), (n, n + i + 1, n + i)))
    return (
        cercle,
        tuple(k for face in faces for i in face for k in (3 * i, 3 * i + 1, 3 * i + 2)),
        Struct("<" + str(9 * len(faces)) + "f"),
    )


PATRONS = {n: _patron(n) for n in (6, 7)}


def sommets(t):
    x, y, z, _, e, h, _, n = t
    if n == 6:
        bas, haut, r0, r1 = y - 0.62, y + 2.33 * h, 0.358 * e, 0.243 * e
    elif n == 7:
        bas, haut, r0, r1 = y - 0.4, y + 2.7, 0.299 * e, 0.248 * e
    else:
        raise ValueError(f"Coque d’arbre inconnue à {x}, {z}")
    return tuple(
        c
        for r, v in ((r0, bas), (r1, haut))
        for a, b in PATRONS[n][0]
        for c in (x + r * a, v, z + r * b)
    )


def patrons():
    """Même coque de secours en l’absence du fichier des secteurs."""
    formes = {}
    for n, (_, indices, _) in PATRONS.items():
        v = sommets((0, 0, 0, 0, 1, 1, 1, n))
        formes[str(n)] = [[v[i], v[i + 1], v[i + 2]] for i in indices[::3]]
    return formes


def inserer(motifs, lots, pas, debord):
    # Chaque coque tient dans le débord de sa cellule, même si le tronc
    # chevauche plusieurs cellules. Les faces ne sont jamais tronquées.
    compte = 0
    for nom, poses in motifs.items():
        if not nom.startswith("Bosquet"):
            continue
        for t in poses:
            if len(t) == 7:
                continue
            points = sommets(t)
            x, z = points[::3], points[2::3]
            a, b = min(x), min(z)
            if max(x) - a > debord or max(z) - b > debord:
                raise ValueError(f"Tronc hors marge à {a}, {b}")
            _, indices, bloc = PATRONS[t[7]]
            lots[int(a // pas), int(b // pas)].extend(
                bloc.pack(*(points[i] for i in indices))
            )
            compte += 1
    return compte
