"""Vérification hors ligne des ressources CC0 et production de la notice livrée."""

from pathlib import Path
import hashlib
import json
import re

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


def verifier():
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
