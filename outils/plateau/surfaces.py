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
    """Vérifier le relief et les coutures dans les triangles livrés."""
    for nom,pts,tri,_ in surfaces(chemin):
        # Un coude de ferronnerie à angle droit écrasait sa section
        # lors du transport de la normale. Éprouver le résultat exporté.
        a,b,c = pts[tri].transpose(1,0,2).astype(float)
        aire = np.linalg.norm(np.cross(b-a,c-a),axis=1)
        if not len(aire) or not np.isfinite(aire).all() or aire.min()<=1e-10:
            raise ValueError(f"{chemin.name} · surface vide ou triangle écrasé dans {nom}")
        doubles = faces_reprises(pts,tri)
        if doubles:
            raise ValueError(f"{chemin.name} · {doubles} faces superposées dans {nom}")


def faces_reprises(pts, tri):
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
    return len(tri)-len(np.unique(cle))
