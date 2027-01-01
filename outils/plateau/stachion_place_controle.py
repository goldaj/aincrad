"""Contrôler les appuis de Stachion, le portail et les rues d'après les GLB.

python -B outils/plateau/stachion_place_controle.py [racine de la partie exportée]
Lecture seule, depuis le dépôt. Ce contrôle ne remplace pas la marche dans Godot.
"""
import json
from pathlib import Path
import struct
import sys

import numpy as np
from shapely import LineString, MultiPoint, box

RACINE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE / "outils"))
from atelier3d.commun import scene_assets  # noqa: E402


def triangles(path, origine=(2200., 15., -2420.)):
    data = path.read_bytes()
    taille = struct.unpack_from("<I", data, 12)[0]
    doc = json.loads(data[20:20 + taille])
    debut = taille + 28

    def canal(index):
        a = doc["accessors"][index]
        b = doc["bufferViews"][a["bufferView"]]
        start = debut + a.get("byteOffset", 0) + b.get("byteOffset", 0)
        n = {"VEC3": 3, "SCALAR": 1}[a["type"]]
        fmt = {5123: "<u2", 5125: "<u4", 5126: "<f4", 5121: "u1"}[a["componentType"]]
        assert "byteStride" not in b or b["byteStride"] == n * np.dtype(fmt).itemsize
        return np.frombuffer(data, fmt, a["count"] * n, start)

    for node in doc["nodes"]:
        if "mesh" not in node:
            continue
        assert not set(node).intersection(("translation", "rotation", "matrix", "scale"))
        for part in doc["meshes"][node["mesh"]]["primitives"]:
            positions = canal(part["attributes"]["POSITION"]).reshape(-1, 3).astype(float)
            assert np.isfinite(positions).all() and part.get("mode", 4) == 4
            faces = positions[canal(part["indices"])].reshape(-1, 3, 3) - origine
            yield node["name"], faces


def marches(appuis):
    p, q, r = appuis.transpose(1, 0, 2)
    a, b = q - p, r - p
    denom = a[:, 0] * b[:, 2] - b[:, 0] * a[:, 2]
    ok = np.abs(denom) > .00001
    p, a, b, denom = p[ok], a[ok], b[ok], denom[ok]

    def hauteur(x, z):
        x1, z1 = x - p[:, 0], z - p[:, 2]
        u = (x1 * b[:, 2] - z1 * b[:, 0]) / denom
        v = (z1 * a[:, 0] - x1 * a[:, 2]) / denom
        h = p[:, 1] + u * a[:, 1] + v * b[:, 1]
        return np.max(h[(u >= -1e-6) & (v >= -1e-6) & (u + v <= 1.000001) & (h < 2.4)], initial=0.)

    assert abs(hauteur(0, 0) - .07) < .001
    assert abs(hauteur(0, 18.) - .052) < .001
    for s in (-1, 1):
        for x in (-1.6, 0., 1.6):
            profil = np.array([hauteur(s * 16.631 + x, z) for z in np.linspace(-45.56, -25.52, 503)])
            assert abs(profil.max() - 1.361) < .001 and np.abs(np.diff(profil)).max() < .019


def verifier(export):
    dossier = export / "jeu/art/stachion"
    doc = json.loads((export / "jeu/monde/quartiers_stachion.json").read_text(encoding="utf-8"))
    lots = doc["chantiers"]["PlaceStachion"]["lots"]
    audit = scene_assets.audit(dossier, {"schema": "scene-3d/1",
                                    "glb": [nom + ".glb" for nom in lots],
                                    "attributes": ["POSITION", "NORMAL", "TEXCOORD_0", "TEXCOORD_1", "COLOR_0"]})
    contacts = []
    obstacles = []
    noms = set()
    for lot in lots:
        for nom, tri in triangles(dossier / (lot + ".glb")):
            assert nom not in noms
            noms.add(nom)
            assert np.max(abs(tri[:, :, [0, 2]])) < 56.
            if nom == "DamierStachion":
                aire = np.linalg.norm(np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]), axis=1).sum() / 2
                assert abs(aire - (48.6 ** 2 - 1.8 ** 2)) < .1
            if nom.startswith("Appuis"):
                contacts.append(tri)
                for f in tri[(tri[:, :, 1].min(axis=1) < 2.25) & (tri[:, :, 1].max(axis=1) > .146)]:
                    obstacles.append((nom, MultiPoint(f[:, [0, 2]]).convex_hull))
    assert {"DamierStachion", "HaloStachion", "AppuisPlace"} <= noms and len(contacts) == 8
    marches(np.concatenate(contacts))
    traces = json.loads((RACINE / "docs/cartes/006-v1/donnees/traces.json").read_text(encoding="utf-8-sig"))
    routes = 0
    ecarts = []
    for voie in traces["voies"] + traces["rues"]:
        ligne = LineString(np.array(voie["trace"]) - [2200., -2420.]).intersection(box(-56., -56., 56., 56.))
        if ligne.is_empty:
            continue
        marge = voie["largeur"] / 2.
        distance, nom = min((ligne.distance(poly), nom) for nom, poly in obstacles)
        ecarts.append((round(distance - marge, 3), nom))
        routes += 1
    assert routes == 9 and min(ecarts)[0] >= -.001, ecarts
    print(audit, len(noms), "objets,", routes, "passages, marge minimale hors demi-largeur", min(ecarts))


if __name__ == "__main__":
    verifier(Path(sys.argv[1]) if len(sys.argv) > 1 else RACINE)
