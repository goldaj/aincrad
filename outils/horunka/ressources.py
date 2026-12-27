"""Validation des lots Blender et des ressources CC0, production de la notice livrée."""

from pathlib import Path
import hashlib
import json
import math
import re
import sys
import struct
import zlib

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


def verifier_couvert(monde=ART.parent / "monde"):
    """Vérifier le plateau, les intervalles lisibles et les comptes de chaque couche."""
    profil = json.loads((monde / "quartier.json").read_text(encoding="utf-8"))
    carte = profil["couvert"]
    if carte["etage"] != 1 or carte["fichier"] != "horunka-001.bin":
        raise ValueError("Le quartier doit référencer le plateau 001")
    donnees = (monde / carte["fichier"]).read_bytes()
    sig, etage, n, solides, troncs, arbres, detail, touffes = struct.unpack_from("<4s7I", donnees)
    if sig != b"HC01" or etage != 1 or n != carte["secteurs"] or not 0 < troncs <= solides:
        raise ValueError("En-tête de végétation incohérent")
    if detail != profil["details"] or touffes != sum(profil["semis"]):
        raise ValueError("Végétation en désaccord avec le quartier")
    # Même cylindre que la capsule du promeneur rencontrera dans Godot.
    # Vérifier la dernière étape, après conversion des positions en 32 bits.
    cases = {}
    for i in range(troncs):
        x, _, z, r, h = struct.unpack_from("<5f", donnees, 32 + 24 * n + 20 * i)
        if not (0 < r <= 4 and 0 < h <= 6.1 and abs(x) <= 335 and abs(z) <= 335):
            raise ValueError(f"Tronc hors de la zone physique à la ligne {i}")
        u, v = math.floor(x / 8), math.floor(z / 8)
        for a in range(u - 1, u + 2):
            for b in range(v - 1, v + 2):
                for p, q, s in cases.get((a, b), ()):
                    if math.hypot(p - x, q - z) < r + s:
                        raise ValueError(f"Troncs confondus au voisinage de {x:.2f} {z:.2f}")
        cases.setdefault((u, v), []).append((x, z, r))
    plages = [range(6), [0], [0], range(7), range(7, 44), [0, 1], [2], [3]]
    totaux = [0] * len(plages)
    cles = set()
    adresse = 32 + 24 * n + 20 * solides
    for i in range(n):
        b, x, z, offset, taille, brut = struct.unpack_from("<3i3I", donnees, 32 + 24 * i)
        if (
            not 0 <= b < len(plages)
            or (b, x, z) in cles
            or adresse != offset
            or not 0 < taille <= brut <= 393216
        ):
            raise ValueError(f"Secteur incompatible à la ligne {i}")
        cles.add((b, x, z))
        adresse += taille
        bloc = donnees[offset:adresse]
        if taille < brut:
            bloc = zlib.decompress(bloc)
        if len(bloc) != brut:
            raise ValueError(f"Lecture incomplète du secteur {i}")
        pos = 0
        while pos + 8 <= brut:
            espece, nombre = struct.unpack_from("<II", bloc, pos)
            if not nombre or espece not in plages[b]:
                raise ValueError(f"Lot de végétation incompatible dans le secteur {i}")
            totaux[b] += nombre
            pos += 8 + 48 * nombre
        if pos != brut:
            raise ValueError(f"Alignement invalide du secteur {i}")
    if (
        adresse != len(donnees)
        or totaux != carte["instances"]
        or totaux[:3] != [arbres] * 3
        or sum(totaux[3:5]) != detail
        or sum(totaux[5:]) != touffes
    ):
        raise ValueError("Nombre de transformations incompatible avec les secteurs")
    print(f"{n} secteurs de végétation vérifiés sur le plateau {etage:03}.")
    return n


def verifier():
    verifier_geometrie()
    verifier_couvert()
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
