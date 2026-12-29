"""Contrôler le raccord des sols de la vallée et de l’ouest après export Blender.

Les GLB du projet portent directement les positions locales X, Y, Z.
Comparer les arêtes réellement indexées, même si plusieurs sommets GLB
partagent une position (normales de facettes ou discontinuités de texture).
"""

import argparse
from collections import defaultdict
import json
from math import atan2, isfinite, pi
import mmap
from pathlib import Path
from struct import Struct, unpack_from, error as ErreurBinaire


X = -425.0
NORD, SUD = -750.0, 1500.0


def exiger(ok, message):
    if not ok:
        raise ValueError(message)


def triangles(glb):
    """Lire les seuls accesseurs du relief dans le GLB mappé en lecture seule."""
    magic, version, taille, n, nature = unpack_from("<4sIII4s", glb)
    exiger((magic, version, taille, nature) == (b"glTF", 2, len(glb), b"JSON"), "En-tête GLB")
    doc = json.loads(glb[20 : 20 + n])
    taille_bin, nature = unpack_from("<I4s", glb, 20 + n)
    debut = 28 + n
    exiger(nature == b"BIN\0" and debut + taille_bin == taille, "Bloc binaire absent ou tronqué")

    def lecteur(i, genre):
        a = doc["accessors"][i]
        vue = doc["bufferViews"][a["bufferView"]]
        exiger(a["type"] == genre and vue["buffer"] == 0 and "sparse" not in a, f"Accesseur {i} inattendu")
        types = {"SCALAR": {5121: "B", 5123: "H", 5125: "I"}, "VEC3": {5126: "3f"}, "VEC2": {5126: "2f"}}
        fmt = Struct("<" + types[genre][a["componentType"]])
        pas = vue.get("byteStride", fmt.size)
        premier = debut + vue.get("byteOffset", 0)
        base = premier + a.get("byteOffset", 0)
        fin = base + (a["count"] - 1) * pas + fmt.size
        exiger(
            pas >= fmt.size and debut <= premier <= base < fin <= premier + vue["byteLength"] <= taille,
            f"Plage {i}",
        )

        def lire(j):
            if not 0 <= j < a["count"]:
                raise ValueError(f"Indice {j} invalide dans l’accesseur {i}")
            return fmt.unpack_from(glb, base + j * pas)

        return lire

    racines = doc["scenes"][doc.get("scene", 0)]["nodes"]
    for i, noeud in enumerate(doc["nodes"]):
        if "mesh" not in noeud:
            continue
        mesh = doc["meshes"][noeud["mesh"]]
        if not noeud.get("name", mesh.get("name", "")).startswith("Relief_"):
            continue
        exiger(
            i in racines and not {"translation", "rotation", "scale", "matrix"}.intersection(noeud),
            "Relief hors de la scène ou avec transformation de nœud",
        )
        for p in mesh["primitives"]:
            exiger(p.get("mode", 4) == 4, "Le relief doit être triangulé")
            pos = lecteur(p["attributes"]["POSITION"], "VEC3")
            uv = lecteur(p["attributes"]["TEXCOORD_0"], "VEC2")
            indice = lecteur(p["indices"], "SCALAR")
            count = doc["accessors"][p["indices"]]["count"]
            exiger(count % 3 == 0, "Triangle incomplet")
            for j in range(0, count, 3):
                ids = indice(j)[0], indice(j + 1)[0], indice(j + 2)[0]
                yield (pos(ids[0]), pos(ids[1]), pos(ids[2])), ids, uv


def bord(faces, sens):
    """sens = +1 pour la vallée, −1 pour l’ouest. Angles mesurés vers l’intérieur."""
    sommets, segments, angles = {}, [], defaultdict(list)
    for points, ids, uv in faces:
        distance = min(sens * (p[0] - X) for p in points)
        if distance > 0:
            continue
        exiger(distance == 0, f"Débordement sur l’autre secteur · {points}")
        a, b, c = points
        exiger(
            (b[2] - a[2]) * (c[0] - a[0]) > (b[0] - a[0]) * (c[2] - a[2]),
            f"Face inversée ou plate · {points}",
        )
        coupe = []
        for i, (x, h, z) in enumerate(points):
            if x != X:
                continue
            valeur = (x, h, z, *uv(ids[i]))
            exiger(all(map(isfinite, valeur)) and NORD <= z <= SUD, "Sommet de bord invalide")
            exiger(sommets.setdefault(z, valeur) == valeur, f"Hauteur ou UV0 divergent à Z = {z}")
            coupe.append(z)
            angles[z].append(
                sorted(atan2(points[k][2] - z, sens * (points[k][0] - X)) for k in (i - 1, (i + 1) % 3))
            )
        if len(coupe) == 2:
            segments.append(sorted(coupe))
    precedent = NORD
    for a, b in sorted(segments):
        exiger(a == precedent, f"Trou ou recouvrement entre Z = {precedent} et {a}")
        precedent = b
    exiger(
        precedent == SUD and len(sommets) == len(segments) + 1, f"Bord incomplet · dernier Z = {precedent}"
    )
    # Une face peut manquer ou se superposer en ne touchant la coupe que par un coin.
    for z, parts in angles.items():
        precedent = 0 if z == NORD else -pi / 2
        for a, b in sorted(parts):
            exiger(a == precedent, f"Trou ou recouvrement autour du sommet Z = {z}")
            precedent = b
        exiger(precedent == (0 if z == SUD else pi / 2), f"Éventail incomplet à Z = {z}")
    return sommets


def verifier(dossier):
    bords = []
    for nom, sens in (("vallee", 1), ("ouest", -1)):
        with (
            (dossier / (nom + ".glb")).open("rb") as f,
            mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as glb,
        ):
            try:
                bords.append(bord(triangles(glb), sens))
            except ValueError as exc:
                raise ValueError(f"{nom}.glb · {exc}") from exc
    a, b = bords
    for z in sorted(a.keys() | b.keys()):
        if a.get(z) != b.get(z):
            raise ValueError(f"Écart à Z = {z} · vallée {a.get(z)} · ouest {b.get(z)}")
    print(
        f"X = {X} m · {len(a)} sommets XYZ et UV0 identiques · {len(a) - 1} segments continus sur {SUD - NORD} m"
    )


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--racine", type=Path, default=Path(__file__).resolve().parents[2])
    try:
        verifier(cli.parse_args().racine / "jeu/art/urbus")
    except (ValueError, KeyError, IndexError, OSError, ErreurBinaire) as exc:
        cli.error(str(exc))
