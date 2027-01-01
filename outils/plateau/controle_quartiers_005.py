"""Audit des recettes du 005 sans charger les triangles dans le moteur."""
from math import isfinite
from pathlib import Path

from ateliers_005 import SCENES_005
from controle_annexe import verifier_annexe
from verifier_quartiers import lire, relever_modeles, verifier_poses


def verifier(racine):
    art = racine/"jeu/art/karluin"
    registre = lire(racine/"jeu/monde/quartiers_karluin.json")
    if registre["format"] != "aincrad.quartiers/1":
        raise ValueError("Format des quartiers")
    d = registre["chantiers"]
    recettes = set(SCENES_005.values())
    if set(d) != recettes - {SCENES_005["cristal"]}:
        raise ValueError(f"Chantier absent ou inconnu · {set(d) ^ (recettes - {SCENES_005['cristal']})}")
    for source in recettes:
        if not (racine/f"sources/plateau/{source}.blend").is_file():
            raise ValueError(f"Source éditable absente · {source}")
    modeles = {a.stem: relever_modeles(a) for a in art.glob("*.glb")}
    pris = {"tour_cristal"}
    auteurs = {"tour_cristal": SCENES_005["cristal"]}
    if not {"AppuisChambreRonde", "AppuisRampeMurale", "AppuisPorteBasse"} <= modeles["tour_cristal"]:
        raise ValueError("Contacts de la tour")
    poses = 0
    for chantier, fiche in d.items():
        for cle in set(fiche["lots"]) | set(fiche.get("exports", ())):
            if cle in auteurs or cle not in modeles:
                raise ValueError(f"{chantier} · {cle} absent ou déjà produit par {auteurs.get(cle)}")
            auteurs[cle] = chantier
        for cle, (x, z, u, v) in fiche["lots"].items():
            if not (x < u and z < v and all(map(isfinite, (x, z, u, v)))):
                raise ValueError(f"{chantier} · limites invalides de {cle}")
            pris.add(cle)
        for cle, cellules in fiche["instances"].items():
            pris.add(cle)
            for cellule, objets in cellules.items():
                poses += verifier_poses(cellule, cle, objets, modeles)
        for cle in fiche.get("appuis", ()):
            if not any(n.startswith("Appuis") for n in modeles.get(cle, ())):
                raise ValueError(f"{chantier} · contacts absents dans {cle}")
        for cle, banque in fiche.get("automates", {}).items():
            if cle not in fiche["lots"]:
                raise ValueError(f"{chantier} · support absent de {banque}")
            pris.add(banque)
    for nom in ("karluin_voies","karluin_voies_proches"):
        cellules,occurrences = verifier_annexe(racine/"jeu/monde"/(nom+".bin"),modeles,pris)
        print(f"{nom} · {cellules} cellules · {occurrences} poses")
        poses += occurrences
    if pris != set(modeles):
        raise ValueError(f"Lots manquants ou inutilisés · {sorted(set(modeles) ^ pris)}")
    print(f"Karluin · {len(recettes)} recettes · {len(pris)} banques · {poses} poses")


if __name__ == "__main__":
    verifier(Path(__file__).resolve().parents[2])
