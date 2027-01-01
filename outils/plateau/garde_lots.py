"""Réserver les sorties GLB avant l'écriture d'un chantier Blender.

Les lots géographiques et les modèles répliqués ont le même dossier.
Une pose emprunte un modèle à un autre chantier sans en prendre la propriété.
"""
from pathlib import Path
import json


def verifier_sorties(art, chantiers, nom, sorties, *, modeles=()):
    demandes = {}
    for cle in sorties:
        if not cle or any(x in cle for x in ("/", "\\", ":")) or cle.strip() != cle:
            raise ValueError(f"{nom} · nom de lot invalide {cle!r}")
        if cle.casefold() in demandes:
            raise ValueError(f"{nom} · sortie répétée {cle}")
        demandes[cle.casefold()] = cle
    # Un lot déclaré comme modèle peut être instancié sans jamais avoir
    # été ajouté à la scène. Les simples emprunts ne déclarent aucun modèle.
    absents = sorted(set(modeles) - set(demandes.values()))
    if absents:
        raise ValueError(f"{nom} · modèles non exportés {absents}")
    for scene, fiche in chantiers.items():
        if scene == nom:
            continue
        for cle in set(fiche["lots"]) | set(fiche.get("exports", ())):
            if cle.casefold() in demandes:
                raise ValueError(f"{nom} · {cle}.glb appartient à {scene}")
    # Les anciens registres décrivent les lots de terrain mais pas toujours
    # l'auteur des modèles. Une scène nouvelle ne doit jamais les écraser.
    avant = chantiers.get(nom)
    if avant is None or "exports" in avant:
        connus = {x.casefold() for x in (avant or {}).get("exports", ())}
        for f in Path(art).glob("*.glb"):
            cle = f.stem.casefold()
            if cle in demandes and cle not in connus:
                raise ValueError(f"{nom} · {f.name} existe déjà dans {f.parent.name}")


def reserver(racine, plateau, nom, lots, *, modeles=()):
    racine = Path(racine)
    f = racine/"jeu/monde"/f"quartiers_{plateau}.json"
    registre = json.loads(f.read_text(encoding="utf-8"))["chantiers"] if f.is_file() else {}
    verifier_sorties(racine/"jeu/art"/plateau, registre, nom, lots, modeles=modeles)
    return sorted(lots)
