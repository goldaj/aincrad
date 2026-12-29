"""Les cinq accès des terrasses du levant. Édition 002-v1, en mètres locaux X, Z, Y.

Les centres suivent reperes.csv et les ouvrages de sites.cjs. Les courtes
approches et les replats sont proposés pour la marche à hauteur d’œil.
"""

import numpy as np


# Indices du jeu. Depuis Urbus pour falun et depuis le verger pour les deux autres.
DEPARTS = {
    "fossiles": ("falun", 317),
    "clocher": ("falun", 612),
    "corniche": ("falun", 710),
    "pigeonnier": ("vergers", 141),
    "carriere": ("rouge", 244),
}


def chemins():
    """De la station V1 au bord du motif, sans traverser les emprises."""
    from urbus_plan import lire, local

    troncons = lire("itineraires.json")["troncons"]
    # Points intermédiaires calés sur les triangles à 5 m. Le banc de
    # fossiles s’aborde à l’ouest et le pigeonnier par sa façade nord.
    acces = {
        "fossiles": [
            [2029.0, 222.0, 3.076],
            [2030.0, 225.0, 3.083],
            [2030.6, 228.0, 3.107],
        ],
        "clocher": [
            [3117.0, 830.0, 3.202],
            [3120.0, 827.0, 3.351],
            [3122.5, 825.0, 3.525],
            [3125.0, 823.333, 3.695],
            [3127.0, 822.0, 3.781],
            [3128.714, 820.0, 3.896],
            [3130.0, 818.5, 3.91],
            [3130.0, 814.5, 3.91],
        ],
        "corniche": [
            [3456.0, 1185.0, 3.97],
            [3452.0, 1190.0, 3.97],
            [3447.0, 1194.0, 3.97],
            [3442.0, 1198.0, 3.97],
        ],
        "pigeonnier": [
            [3782.0, 1612.5, 3.11],
            [3781.0, 1615.5, 3.102],
            [3781.0, 1618.4, 3.09],
        ],
        "carriere": [
            [3210.55, 2189.45, 4.062],
            [3208.875, 2186.125, 4.084],
            [3208.2, 2185.0, 4.127],
            [3207.0, 2183.0, 4.306],
            [3205.8, 2180.0, 4.497],
            [3205.0, 2178.0, 4.647],
            [3205.0, 2175.0, 4.862],
            [3205.0, 2170.0, 5.093],
            [3205.0, 2164.5, 5.17],
        ],
    }
    for nom, (axe, i) in DEPARTS.items():
        points = troncons[axe]["points"]
        _, x, z, y = points[i if axe == "falun" else -1 - i]
        acces[nom].insert(0, [*local(x, z), y])
    return acces


def _lisse(t):
    t = np.clip(t, 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def relief(est, sud, terrain, pistes):
    """Appuis et abords. La matrice pistes mesure la distance aux seules voies V1."""
    # Les 7,1 premiers mètres protègent la diagonale complète du carreau
    # traversé par la piste. Le disque de travail du clocher est décalé
    # vers le chemin pour épargner le talus au nord du centre (3130, 808).
    for x0, z0, y0, rayon, raccord in (
        (2041.0, 228.0, 3.13, 16.0, 5.0),
        (3125.0, 817.0, 3.91, 23.0, 16.0),
        (3460.0, 1180.0, 3.97, 46.0, 6.0),
        (3781.0, 1625.0, 3.07, 14.0, 4.0),
    ):
        r = rayon + 14.0
        i = slice(*est.searchsorted([x0 - r, x0 + r]))
        j = slice(*sud.searchsorted([z0 - r, z0 + r]))
        h = terrain[j, i]
        rho = np.hypot(est[None, i] - x0, sud[j, None] - z0)
        f = _lisse((r - rho) / 14.0) * _lisse((pistes[j, i] - 7.1) / raccord)
        h += (y0 - h) * f

    # Quatre rangées de onze blocs, de X 3170 à 3240 et de Z 2141 à 2159.
    i = slice(*est.searchsorted([3140, 3270]))
    j = slice(*sud.searchsorted([2110, 2200]))
    x, z = est[None, i], sud[j, None]
    h = terrain[j, i]
    f = _lisse((60.0 - abs(x - 3205.0)) / 20.0) * _lisse((z - 2115.0) / 20.0)
    f *= _lisse((2190.0 - z) / 25.0) * _lisse((pistes[j, i] - 7.1) / 2.1)
    h += (5.17 - h) * f
