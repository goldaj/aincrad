"""Assombrissement doux précalculé sur les sols. Les positions sont celles du plan des appuis.

Ce champ scalaire ne contient ni couleur, ni détail dessiné. Il reste indépendant des
textures et de la lumière animée. Une tranche par étage, un chargement par lieu.
"""

from base64 import b64encode
from math import ceil
import zlib


def preparer(plan, resolution=14.0):
    import numpy as np

    niveaux = sorted({y for x, z, w, p, y in plan["pieces"]})
    if not 0 < len(niveaux) <= 4:
        raise ValueError(f"{plan['nom']} possède {len(niveaux)} sols distincts, choisir les niveaux à projeter")
    x0 = min(x - w * 0.5 for x, z, w, p, y in plan["pieces"]) - 0.392
    z0 = min(z - p * 0.5 for x, z, w, p, y in plan["pieces"]) - 0.392
    l = max(x + w * 0.5 for x, z, w, p, y in plan["pieces"]) - x0 + 0.392
    d = max(z + p * 0.5 for x, z, w, p, y in plan["pieces"]) - z0 + 0.392
    # Une génération reproductible quel que soit le profil graphique de la machine.
    nx, nz = (max(8, min(512, ceil(e * resolution))) for e in (l, d))
    X = x0 + (np.arange(nx) + 0.5) * l / nx
    Z = z0 + (np.arange(nz) + 0.5) * d / nz
    couches = np.zeros((len(niveaux), nz, nx), dtype=np.uint8)

    def ombre(x, z, w, p, y, h, rond=False):
        for i, sol in enumerate(niveaux):
            if y > sol + 0.13 or y + h < sol + 0.16:
                continue
            t = min(1.0, (h + y - sol) * 0.571)
            portee = 0.211 + 0.37 * t
            x1, x2 = X.searchsorted([x - w * 0.5 - 1.42, x + w * 0.5 + 1.42])
            z1, z2 = Z.searchsorted([z - p * 0.5 - 1.42, z + p * 0.5 + 1.42])
            if x1 >= x2 or z1 >= z2:
                continue
            u = np.abs(X[None, x1:x2] - x)
            v = np.abs(Z[z1:z2, None] - z)
            if rond:
                q = np.maximum(0.0, np.hypot(u, v) - 0.49 * w)
            else:
                q = np.hypot(np.maximum(0.0, u - 0.448 * w), np.maximum(0.0, v - 0.448 * p))
            ombre = (0.333 * np.exp(-q * 13.8) + 0.667 * np.exp(-q * 2.311 / portee)) * (0.589 + 0.394 * t)
            sortie = couches[i, z1:z2, x1:x2]
            np.maximum(sortie, np.rint(ombre * 255).astype(np.uint8), out=sortie)

    for a in plan["murs"]:
        ombre(*a)
    for x, z, r, y, h in plan["piliers"]:
        ombre(x, z, r * 2, r * 2, y, h, True)
    plan["contact"] = {
        "taille": [nx, nz],
        "sols": niveaux,
        "borne": [x0, z0, l, d],
        "r8": b64encode(zlib.compress(couches.tobytes(), 9)).decode("ascii"),
    }
