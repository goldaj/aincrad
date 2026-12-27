"""Validation des lots Blender et des ressources CC0, production de la notice livrée."""

from pathlib import Path
import hashlib
import json
import re
import struct

RACINE = Path(__file__).resolve().parents[2]
SOURCES = RACINE / "sources/horunka"
ART = RACINE / "jeu/art"


def catalogue():
    for index, nom in enumerate(("surfaces", "nature")):
        fichier = SOURCES / (nom + ".json")
        for i, element in enumerate(json.loads(fichier.read_text(encoding="utf-8"))):
            if index:
                identifiant, titre = element["id"], element["nom"]
                chemins = element["fichiers"]
                lieu = ART / nom / identifiant
            else:
                if element["couche"] != i or set(element["textures"]) != {
                    "albedo",
                    "normal",
                    "arm",
                    "hauteur",
                }:
                    raise ValueError(f"{nom} · couche incohérente {i}")
                identifiant, titre = element["asset"], element["titre"]
                chemins = {k + ".jpg": v for k, v in element["textures"].items()}
                lieu = ART / nom / element["matiere"]
            if (
                not re.fullmatch(r"[a-z0-9_]+", identifiant)
                or element["source"] != "https://polyhaven.com/a/" + identifiant
            ):
                raise ValueError(f"{nom} · source à contrôler {i}")
            if element["licence"] not in ("CC0-1.0", "https://polyhaven.com/license"):
                raise ValueError(f"{nom} · vérifier la licence de {identifiant}")
            yield lieu, chemins, titre, ", ".join(element["auteurs"]), element["source"]


def verifier_geometrie(art=ART):
    """Les prototypes dépendent désormais de plusieurs GLB. Vérifier la jonction hors ligne."""
    modeles = set()
    objets = set()
    faces = 0
    for lot in ("hameau", "modeles", "horizons", "accessoires"):
        glb = art / (lot + ".glb")
        if not glb.with_suffix(".glb.import").is_file():
            raise FileNotFoundError("Import Godot absent — " + glb.name)
        with glb.open("rb") as f:
            magie, edition, taille, n, genre = struct.unpack("<4sIII4s", f.read(20))
            if (
                magie != b"glTF"
                or edition != 2
                or taille != glb.stat().st_size
                or n > taille - 20
                or genre != b"JSON"
            ):
                raise ValueError(f"{glb.name} · en-tête ou taille incorrecte")
            modele = json.loads(f.read(n))
        for mesh in modele["meshes"]:
            nom = mesh["name"]
            if nom in objets:
                raise ValueError("Objet exporté deux fois — " + nom)
            objets.add(nom)
            if nom.startswith("Modele_"):
                modeles.add(nom.removeprefix("Modele_"))
            for prim in mesh["primitives"]:
                if not {"POSITION", "NORMAL", "COLOR_0", "TEXCOORD_0", "TEXCOORD_1"}.issubset(
                    prim["attributes"]
                ):
                    raise ValueError(f"{nom} · perte des coordonnées, de la couleur ou de la normale")
                faces += modele["accessors"][prim["indices"]]["count"] // 3
    monde = art.parent / "monde"
    lots = json.loads((monde / "pieces.json").read_text(encoding="utf-8"))
    fin = 0
    for item in lots:
        if item["modele"] not in modeles or item["debut"] != fin or item["nombre"] <= 0:
            raise ValueError(f"{item['lieu']} · vérifier les placements de {item['modele']}")
        fin += item["nombre"] * 80
    if not fin or fin != (monde / "pieces.bin").stat().st_size:
        raise ValueError("La taille du tampon de pièces ne correspond pas au catalogue.")
    print(f"{len(objets)} maillages · {faces} triangles de base · {fin // 80} pièces placées.")
    return len(objets), faces, fin // 80


def verifier():
    verifier_geometrie()
    nombre = 0
    notices = ["Ressources de Poly Haven", "CC0 1.0 · https://polyhaven.com/license", ""]
    for lieu, chemins, titre, auteurs, lien in catalogue():
        for nom, fiche in chemins.items():
            f = (lieu / nom).resolve()
            if not f.is_relative_to(ART.resolve()):
                raise ValueError("Chemin de ressource invalide")
            with f.open("rb") as entree:
                if hashlib.file_digest(entree, "sha256").hexdigest() != fiche["sha256"]:
                    raise ValueError("Fichier à contrôler — " + nom)
            if f.suffix in (".jpg", ".gltf") and not Path(str(f) + ".import").is_file():
                raise FileNotFoundError("Import Godot absent — " + nom)
            nombre += 1
        notices.extend([f"{titre} · {auteurs}", lien, ""])
    print(nombre, "fichiers vérifiés par SHA-256.")
    return "\n".join(notices)


if __name__ == "__main__":
    print(verifier())
