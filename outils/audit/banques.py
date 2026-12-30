"""Lister les objets réellement modifiés dans une banque statique de l’atelier.

Un export Blender peut permuter les objets, tampons, matériaux et pointeurs de
l'ensemble de la scène. Comparer les données par nom, sans tolérance géométrique.
Les poses des séries conservées dans les registres du jeu sont à contrôler à part.
"""

import argparse
import json
import struct
import subprocess
from hashlib import sha256
from pathlib import Path


def empreintes(octets):
    signature, version, taille, n, section = struct.unpack_from("<4sIII4s", octets)
    if (signature, version, taille, section) != (b"glTF", 2, len(octets), b"JSON"):
        raise ValueError("Banque glTF 2 binaire attendue")
    doc = json.loads(octets[20 : 20 + n])
    taille, section = struct.unpack_from("<I4s", octets, 20 + n)
    bloc = memoryview(octets)[28 + n :]
    if section != b"BIN\0" or taille != len(bloc) or len(doc["buffers"]) != 1:
        raise ValueError("Un seul tampon intégré attendu")
    if len(doc["scenes"]) != 1 or sorted(doc["scenes"][0]["nodes"]) != list(range(len(doc["nodes"]))):
        raise ValueError("La banque attendue comporte uniquement des objets à la racine")
    if any(doc.get(x) for x in ("textures", "animations", "skins", "extensionsUsed")):
        raise ValueError("Réserver cette comparaison aux banques statiques à couleurs de sommet")

    def acces(i):
        donnee = doc["accessors"][i].copy()
        vue = doc["bufferViews"][donnee.pop("bufferView")]
        if "sparse" in donnee or "byteStride" in vue or vue["buffer"] != 0:
            raise ValueError("Les attributs doivent être contigus")
        depart = vue.get("byteOffset", 0) + donnee.pop("byteOffset", 0)
        composantes = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}[donnee["type"]]
        pas = {5120: 1, 5121: 1, 5122: 2, 5123: 2, 5125: 4, 5126: 4}[donnee["componentType"]]
        fin = depart + donnee["count"] * composantes * pas
        if not (0 <= depart < fin <= vue.get("byteOffset", 0) + vue["byteLength"] <= len(bloc)):
            raise ValueError("Données de sommets hors du tampon")
        return donnee, sha256(bloc[depart:fin]).hexdigest()

    objets = {}
    for noeud in doc["nodes"]:
        objet = noeud.copy()
        nom = objet["name"]
        if nom in objets or "children" in objet:
            raise ValueError("Nom dupliqué ou objet hiérarchique " + nom)
        maille = doc["meshes"][objet.pop("mesh")].copy()
        primitives = []
        for p in maille.pop("primitives"):
            if "targets" in p:
                raise ValueError("Morphologie animée dans " + nom)
            primitives.append(
                dict(
                    p,
                    material=doc["materials"][p["material"]],
                    indices=acces(p["indices"]),
                    attributes={k: acces(v) for k, v in p["attributes"].items()},
                )
            )
        objets[nom] = (objet, maille, primitives)
    return objets


def ecarts(avant, apres):
    return {
        nom: ("ajout" if nom not in avant else "retrait" if nom not in apres else "modification")
        for nom in sorted(avant.keys() | apres.keys())
        if avant.get(nom) != apres.get(nom)
    }


def main():
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("banque", type=Path, help="GLB versionné à vérifier")
    a.add_argument("--depuis", default="HEAD", help="révision Git de référence")
    a.add_argument(
        "--attendus", nargs="*", help="noms exacts des changements admis, rien pour exiger l’identité"
    )
    args = a.parse_args()
    racine = Path(__file__).resolve().parents[2]
    relatif = args.banque.resolve().relative_to(racine).as_posix()
    revision = subprocess.check_output(
        ["git", "rev-parse", "--verify", "--end-of-options", args.depuis + "^{commit}"], cwd=racine, text=True
    ).strip()
    avant = empreintes(
        subprocess.check_output(["git", "cat-file", "blob", revision + ":" + relatif], cwd=racine)
    )
    apres = empreintes(args.banque.read_bytes())
    changements = ecarts(avant, apres)
    print(f"{relatif} · {len(avant.keys() | apres.keys()) - len(changements)} identiques")
    for nom, action in changements.items():
        print(f"  {action} · {nom}")
    if args.attendus is not None and set(args.attendus) != changements.keys():
        raise SystemExit(
            "Écarts avec la liste attendue · " + ", ".join(sorted(set(args.attendus) ^ changements.keys()))
        )


if __name__ == "__main__":
    main()
