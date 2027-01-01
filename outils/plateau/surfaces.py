"""Sommets et indices originaux des GLB mono-matériau exportés par l’atelier."""

import json
import struct

import numpy as np


def surfaces(path, prefixe="", *, canal=0):
    """UV2.x code le matériau. UV2.y donne sa variante ou sa prise au vent."""
    if canal not in (0, 1):
        raise ValueError(f"{path} · canal UV2 inconnu")
    raw = path.read_bytes()
    taille = struct.unpack_from("<I", raw, 12)[0]
    doc = json.loads(raw[20 : 20 + taille])
    debut = 28 + taille

    def donnees(i):
        d = doc["accessors"][i]
        vue = doc["bufferViews"][d["bufferView"]]
        element = {5121: "u1", 5123: "<u2", 5125: "<u4", 5126: "<f4"}[d["componentType"]]
        dimensions = {"VEC3": 3, "VEC2": 2, "SCALAR": 1}[d["type"]]
        if "byteStride" in vue:
            raise ValueError(f"{path} · tampon entrelacé non prévu")
        offset = debut + vue.get("byteOffset", 0) + d.get("byteOffset", 0)
        return np.frombuffer(raw, element, count=d["count"] * dimensions, offset=offset)

    for x in doc["meshes"]:
        if not x["name"].startswith(prefixe):
            continue
        if len(x["primitives"]) != 1:
            raise ValueError(f"{x['name']} · nombre de matériaux inattendu")
        prim = x["primitives"][0]
        pts = donnees(prim["attributes"]["POSITION"]).reshape(-1, 3)
        idx = donnees(prim["indices"]).reshape(-1, 3)
        nature = donnees(prim["attributes"]["TEXCOORD_1"])[canal::2]
        yield x["name"], pts, idx, nature


def verifier_surfaces(chemin):
    bilan_surfaces(chemin)


def bilan_surfaces(chemin):
    """Vérifier le relief et les coutures dans les triangles livrés."""
    maillages = triangles = 0
    for nom,pts,tri,_ in surfaces(chemin):
        # Un coude de ferronnerie à angle droit écrasait sa section
        # lors du transport de la normale. Éprouver le résultat exporté.
        a,b,c = pts[tri].transpose(1,0,2).astype(float)
        aire = np.linalg.norm(np.cross(b-a,c-a),axis=1)
        invalides = np.flatnonzero(~np.isfinite(aire) | (aire<=1e-10))
        if not len(aire):
            raise ValueError(f"{chemin.name} · surface vide dans {nom}")
        if len(invalides):
            raise ValueError(f"{chemin.name} · triangle écrasé dans {nom} · {situer(pts,tri,invalides[0])}")
        doubles, indice = _reprises(pts,tri)
        if doubles:
            raise ValueError(f"{chemin.name} · {doubles} faces superposées dans {nom} · {situer(pts,tri,indice)}")
        maillages += 1
        triangles += len(tri)
    if not maillages:
        raise ValueError(f"{chemin.name} · aucune surface")
    return maillages, triangles


def _reprises(pts, tri):
    """Repérer deux triangles de même orientation aux mêmes positions.

    Deux pierres accolées peuvent partager un plan. Leurs faces de contact
    ont des sens opposés. Les coutures de normales et d'UV peuvent aussi
    donner plusieurs indices à un même coin du maillage exporté.
    """
    coins = np.ascontiguousarray(pts, dtype="<f4").copy()
    coins[coins == 0] = 0  # +0 et -0 décrivent la même position.
    vecteurs = coins.view(np.dtype((np.void, 12))).reshape(-1)
    _, identifiants = np.unique(vecteurs, return_inverse=True)
    t = identifiants.reshape(-1)[tri]
    # Commencer par le plus petit indice, en gardant le sens du tour.
    sommets = (np.argmin(t, axis=1)[:, None]+np.arange(3)[None, :])%3
    faces = np.take_along_axis(t, sommets, axis=1)
    cle = np.ascontiguousarray(faces).view(np.dtype((np.void, faces.itemsize*3)))
    doubles = len(tri)-len(np.unique(cle))
    if not doubles:
        return 0, None
    _, indices, comptes = np.unique(cle, return_index=True, return_counts=True)
    repetees = indices[comptes>1]
    return doubles, int(repetees.min())


def faces_reprises(pts, tri):
    """Nombre de triangles surnuméraires, comme pour les premières recettes."""
    return _reprises(pts, tri)[0]


def situer(pts, tri, indice):
    """Repère local GLB en mètres, avant toute transformation de nœud."""
    x,y,z = pts[tri[indice]].mean(axis=0, dtype="f8")
    return f"triangle {indice}, centre XYZ ({x:.4f}, {y:.4f}, {z:.4f})"


def main():
    from argparse import ArgumentParser
    from pathlib import Path
    import subprocess
    import sys

    parser = ArgumentParser(description=__doc__)
    parser.add_argument("banques", nargs="*", type=Path, help="Fichiers GLB à relire")
    parser.add_argument("--depuis", help="Inclure les GLB ajoutés ou modifiés sous jeu/art depuis ce commit, même non suivis")
    args = parser.parse_args()
    banques = set(p.resolve() for p in args.banques)
    if args.depuis:
        racine = Path(__file__).resolve().parents[2]

        def git(*options):
            return subprocess.check_output(["git", *options], cwd=racine)

        base = git("rev-parse","--verify","--end-of-options",args.depuis+"^{commit}").decode().strip()
        suivis = git("diff","--no-renames","--name-only","--diff-filter=AMT","-z",base,"--","jeu/art")
        nouveaux = git("ls-files","--others","--exclude-standard","-z","--","jeu/art")
        for nom in (suivis+nouveaux).decode("utf-8").split("\0"):
            if nom.lower().endswith(".glb"):
                banques.add(racine/nom)
    if not banques:
        if not args.depuis:
            parser.error("Indiquer au moins une banque ou --depuis.")
        print("Aucune banque GLB modifiée")
        return 0
    echecs = 0
    maillages = triangles = 0
    for fichier in sorted(banques):
        try:
            n, t = bilan_surfaces(fichier)
        except (ValueError, KeyError, OSError, IndexError, struct.error) as erreur:
            print(f"{fichier} · {erreur}",file=sys.stderr)
            echecs += 1
        else:
            maillages += n
            triangles += t
    print(f"{len(banques)} banques · {maillages} maillages et {triangles} triangles conformes · {echecs} banques à revoir")
    return int(bool(echecs))


if __name__ == "__main__":
    raise SystemExit(main())
