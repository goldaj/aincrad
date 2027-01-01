"""Blender sans écran, arguments après -- dossier_de_sortie puis e00012 ou e00016."""
from importlib import import_module
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ensembles_blender as ens
from interieurs_001_blender import exemplaires
from contact_logis import preparer
from surfaces import verifier_surfaces
from tremies import verifier, verifier_passages

SCENES = {"e00012": "MaisonE00012", "e00016": "FilsIndigoE00016"}


def fabriquer(dossier, cle):
    nom = SCENES[cle]
    recette = import_module("interieur_" + cle)
    matieres = ens.preparer()
    piece = recette.construire()
    preparer(piece.plan)
    objets = [o.finir(matieres) for o in piece.lots.values()]
    exemplaires(objets, piece.plan)
    print(cle, "passages", verifier_passages(piece.passages), "volées", verifier(piece.plan["volees"]))
    ens.SCENES[nom] = "interieurs_001"
    ens.livrer(nom, "interieurs_001", {cle: objets}, (0., 4., 4.), 11., masques=("Appuis",))
    verifier_surfaces(dossier / "jeu/art/interieurs_001" / (cle + ".glb"))
    p = dossier / "jeu/monde/interieurs_001_additions" / (cle + ".json")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(piece.plan, ensure_ascii=False, sort_keys=True, allow_nan=False,
                            separators=(",", ":"))+"\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    sortie, adresse = sys.argv[sys.argv.index("--")+1:]
    fabriquer(Path(sortie).resolve(), adresse)
