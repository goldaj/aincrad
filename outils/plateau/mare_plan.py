"""Du parvis à la Mare des racines. Mètres locaux X est, Z sud.

Le contour humide reprend les trois ondulations de sites.cjs, sans le bruit
aléatoire du trait imprimé. Les accès au ponton sont des sentes du projet.
"""

import math
import numpy as np
from ponton_002 import RACCORDS, Y_TABLIER, axe, fanaux

CENTRE = (3470.0, 7050.0)
EAU = 0.50
CAP = 0.16
C, S = math.cos(CAP), math.sin(CAP)


def rayon(t):
    return 1.0 + 0.07 * np.sin(3 * t) + 0.06 * np.cos(5 * t) + 0.038 * np.sin(8 * t)


def rive(t, k=1.0):
    r = k * rayon(t)
    a, b = 103.0 * r * np.cos(t), 71.0 * r * np.sin(t)
    return 3470.0 + a * C - b * S, 7050.0 + a * S + b * C


def distance(x, z):
    a, b = x - 3470.0, z - 7050.0
    u, v = (a * C + b * S) / 103.0, (b * C - a * S) / 71.0
    return (np.hypot(u, v) - rayon(np.arctan2(v, u))) * 79.0


def _lisse(v):
    v = np.clip(v, 0.0, 1.0)
    return v * v * (3.0 - 2.0 * v)


def sentes(q):
    return {
        "sud": [
            q.pistes["bambou"][352][:2],
            [3509.0, 7180.0],
            [3503.0, 7168.0],
            [3490.0, 7155.0],
            [3484.0, 7133.0],
            list(RACCORDS[1][:2]),
        ],
        "nord": [
            q.pistes["brume"][14][:2],
            [3640.0, 7047.0],
            [3620.0, 7025.0],
            [3599.0, 7017.0],
            [3573.0, 7014.0],
            list(RACCORDS[0][:2]),
        ],
        "joncs": [q.pistes["bambou"][233][:2], [2955.0, 7367.0], [2950.0, 7353.0]],
    }


def plan(q):
    return dict(
        ponton=[list(p) for p in axe()],
        sentes=sentes(q),
        lampes=[list(p) for p in fanaux()],
    )


def ecart(x, z, ligne):
    d = np.inf
    for (u, v), (a, b) in zip(ligne, ligne[1:]):
        du, dv = a - u, b - v
        t = np.clip(((x - u) * du + (z - v) * dv) / (du * du + dv * dv), 0, 1)
        d = np.minimum(d, np.hypot(x - u - t * du, z - v - t * dv))
    return d


def relief(q, est, sud, terrain, pistes):
    j = slice(*sud.searchsorted([6870, 7255]))
    i = slice(*est.searchsorted([3260, 3710]))
    x, z = np.meshgrid(est[i].astype(float), sud[j].astype(float))
    h = terrain[j, i]
    # Fond en pente douce, rive claire. Maintenir les cotes des deux voies V1.
    d = distance(x, z)
    sec = (
        1.06
        + 0.32 * _lisse((d - 6.0) / 13.0)
        + 0.12 * np.sin(x * 0.17) * np.cos(z * 0.095)
    )
    but = 0.045 + 0.91 * _lisse((d + 9.0) / 18.0)
    but += (sec - but) * _lisse((d - 5.0) / 8.0)
    h += (but - h) * _lisse((50.0 - d) / 24.0) * _lisse((pistes[j, i] - 5.0) / 12.0)
    for nom, (u, v, tx, tz) in zip(("nord", "sud"), RACCORDS):
        # La pente se poursuit sous les planches. La première rangée s'encastre dans la terre.
        r = np.hypot(x - u, z - v)
        avance = ((x - u) * tx + (z - v) * tz) * (1.0 if nom == "nord" else -1.0)
        cote = Y_TABLIER - 0.09 * np.clip(avance, 0, 9.0)
        influence = _lisse((13.0 - r) / 6.0)
        h += (cote - h) * influence
        voie = sentes(q)[nom]
        b = ecart(x, z, voie)
        h += (
            np.maximum(0.0, 1.24 - h)
            * _lisse((7.0 - b) / 3.0)
            * _lisse((r - 6.0) / 5.0)
        )
