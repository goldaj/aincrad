"""Validation des lots Blender et des ressources CC0, production de la notice livrée."""

from pathlib import Path
import hashlib
import json
import re
import sys

RACINE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE / "outils"))
from atelier3d.commun import scene_assets  # noqa: E402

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
    """Le profil précise les groupes Blender, les canaux et le format du jeu."""
    contrat = json.loads(Path(__file__).with_name("contrat.json").read_text(encoding="utf-8"))
    resultat = scene_assets.audit(art.parent, contrat)
    nombre, faces, pieces = (resultat[k] for k in ("meshes", "triangles", "instances"))
    print(f"{nombre} maillages · {faces} triangles de base · {pieces} pièces placées.")
    return nombre, faces, pieces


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
