"""Empreinte de soleil pour une composition architecturale du premier étage.

Projections parallèles en coordonnées locales du lot. Les faces du GLB
participent toutes, y compris les revers des auvents. Balayer les travées
par lignes évite de dépenser l'aire du rectangle sur les longues diagonales.
Python et NumPy suffisent. Aucun dessin de référence ni caméra requis.
"""

import argparse
from pathlib import Path
import struct
import zlib

import numpy as np
from surfaces import surfaces

RACINE = Path(__file__).resolve().parents[2]
# largeur, profondeur en pixels, x/z de l'angle, pas X et Z, déplacement
# de l'ombre par mètre vertical en sens inverse du rayon qui vise le ciel.
ENSEMBLES = {
    "bazar": (1536, 2560, -16.0, -21.0, 1 / 48, 1 / 52, 0.476, -0.331),
    "ferrures": (1280, 2560, -13.1, -28.0, 1 / 48, 1 / 48, 0.214, -0.421),
    "margelle": (1664, 2880, -18.3, -44.0, 1 / 48, 1 / 48, -0.218, 0.612),
    "pension": (1152, 3216, 6.897, -16.71, 1 / 78, 1 / 78, 1.124, 0.411),
    "cypres": (1920, 1664, -50.48, -30.161, 1 / 18, 1 / 17, -0.318, 0.54),
    "fontainiers": (2304, 2880, -48.0, -63.0, 1 / 32, 1 / 32, 0.317, -0.119),
    "theatre": (2304, 1792, -28., -27., 1 / 40, 1 / 40, -.397, -.316),
    "rosaces": (1792, 2816, -29.0, -60.0, 1 / 29, 1 / 32, -0.216, 0.652),
}


def lignes(mini, maxi):
    n = np.maximum(maxi - mini + 1, 0)
    ind = np.repeat(np.arange(len(n), dtype=np.int32), n)
    pos = np.arange(len(ind), dtype=np.int32) + (mini - (np.cumsum(n, dtype=np.int32) - n))[ind]
    return ind, pos


def eclairer(zbuf, faces):
    h, w = zbuf.shape
    # Intersections de la grande arête et des deux demi-arêtes avec
    # l'ordonnée entière au centre des texels de l'empreinte.
    v = np.take_along_axis(faces, np.argsort(faces[:, :, 1], axis=1)[:, :, None], axis=1)
    ids, z = lignes(
        np.maximum(0, np.ceil(v[:, 0, 1]).astype("i")), np.minimum(h - 1, np.floor(v[:, 2, 1]).astype("i"))
    )
    if not ids.size:
        return
    haut = z >= v[ids, 1, 1]
    k = haut.astype("i")

    def couper(j, b):
        a = v[ids, j]
        r = v[ids, b] - a
        t = ((z - a[:, 1]) / np.maximum(1e-8, r[:, 1])).clip(0, 1.0)
        return a[:, 0] + t * r[:, 0], a[:, 2] + t * r[:, 2]

    u, p = couper(0, 2)
    a, q = couper(k, k + 1)
    gauche = u <= a
    lo, hi = np.minimum(u, a), np.maximum(u, a)
    cote = np.where(gauche, p, q)
    derive = (np.where(gauche, q, p) - cote) / np.maximum(0.00001, hi - lo)
    debut = np.maximum(0, np.ceil(lo).astype("i"))
    fin = np.minimum(w - 1, np.floor(hi).astype("i"))
    # Même sur les grands pignons, limiter la mémoire temporaire.
    for i in range(0, len(ids), 512):
        j, x = lignes(debut[i : i + 512], fin[i : i + 512])
        j += i
        np.maximum.at(zbuf, (z[j], x), cote[j] + derive[j] * (x - lo[j]))


def projeter(faces, params, *, sous_plafond=None):
    w, h, x, z, dx, dz, bx, bz = params
    pic = np.full((h, w), -32.0, dtype="f")
    for nom, p, t, _ in faces:
        if not nom.endswith("_0"):
            continue
        X, Y, Z = p.astype("d").T
        if sous_plafond is not None:
            avant, haut = sous_plafond
            # La carte des couverts est éclairée depuis les croisées latérales.
            # Écarter les plafonds, huisseries et murs à l'aplomb des fenêtres.
            t = t[(Y[t].max(axis=1) <= haut) & (X[t].max(axis=1) < avant)]
        a = np.array([(X - x - Y * bx) / dx - 0.5, (Z - z - Y * bz) / dz - 0.5, Y]).T
        for i in range(0, len(t), 4096):
            eclairer(pic, a[t[i : i + 4096]])
    return pic


def quartier(faces, nom, centre):
    """Réunir les pièces posées séparément pour les ombres d'un quartier."""
    from bati import altitudes
    from bati_plan import famille, plan

    poses = [p for p in plan() if famille(p.nom) == nom]
    cotes = altitudes(poses)
    par_nom = {}
    for p, h in zip(poses, cotes):
        par_nom.setdefault(p.nom + "_0", []).append((p, h))
    for code, sommets, triangles, uv in faces:
        for p, h in par_nom.get(code, []):
            a, b = np.cos(p.angle), np.sin(p.angle)
            x, y, z = (sommets * p.echelle).T
            points = np.column_stack((x * a - z * b, y, z * a + x * b))
            yield code, points + (np.array((p.x, h, p.z)) - centre), triangles, uv


def ecrire(nom, jeu, verifier):
    p = ENSEMBLES[nom]
    chemin = jeu / "monde" / f"lumiere-{nom}.bin"
    faces = surfaces(jeu / "art" / f"bati-{nom}.glb")
    if nom == "fontainiers":
        faces = quartier(faces, nom, (204, 13.4, -3073))
    a = projeter(faces, p, sous_plafond=(20.237, 3.12) if nom == "pension" else None)
    actifs = int((a > -32.0).sum())
    if not actifs or not np.isfinite(a).all() or a.max() > 2048:
        raise ValueError(nom)
    entete = struct.pack("<4sII6f", b"OMB1", *p)
    donnees = a.astype("<f2").tobytes()
    if not verifier:
        chemin.write_bytes(entete + zlib.compress(donnees, 7))
    charge = chemin.read_bytes()
    if charge[: len(entete)] != entete or zlib.decompress(charge[len(entete) :]) != donnees:
        raise ValueError(f"{nom} · ombres à recalculer")
    print(f"{nom} · {actifs} texels éclairés, {len(charge)} octets, plus haut {a.max():.2f} m")


def temoin():
    # Deux surfaces se croisent. Leur ordre et leur normale sont indifférents.
    t = np.array([(0, 1, 2), (0, 2, 3), (4, 5, 6), (4, 6, 7)], dtype="i")
    p = np.array(
        [
            (x, f(x, z), z)
            for f in (lambda x, z: 0.3 * x + 0.12 * z, lambda x, z: 3.85 - 0.24 * x - 0.166 * z)
            for x, z in [(-1.0, -1.0), (9.0, -1.0), (9.0, 9.0), (-1.0, 9.0)]
        ]
    )
    z, x = np.mgrid[0.5:8.0, 0.5:8.0]
    attendu = np.maximum(0.3 * x + 0.12 * z, 3.85 - 0.24 * x - 0.166 * z)
    for tri in (t, t[::-1, ::-1]):
        a = projeter([("cour_0", p, tri, None)], (8, 8, 0.0, 0.0, 1.0, 1.0, 0.0, 0.0))
        if not np.allclose(a, attendu, atol=0.00001):
            raise ValueError("croisement de deux plans")
    # Une lame verticale s'allonge de trois cases vers l'ouest.
    q = np.array([(7, 0, 1), (7, 6, 1), (7, 6, 7), (7, 0, 7.0)])
    a = projeter([("mur_0", q, t[:2], None)], (8, 8, 0.0, 0.0, 1.0, 1.0, 0.5, 0.0))
    if (a > -32).sum() != 18 or a[1, 4] != 5.0 or a[6, 6] != 1.0:
        raise ValueError("sens de projection")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("banques", nargs="*", help="Tous les lots prévus par défaut")
    cli.add_argument("--jeu", type=Path, default=RACINE / "jeu")
    cli.add_argument("--verifier", action="store_true")
    args = cli.parse_args()
    temoin()
    for b in args.banques or ENSEMBLES:
        ecrire(b, args.jeu, args.verifier)
