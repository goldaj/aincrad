"""Rebâtir les volumes du 008 sur son disque, un fichier Blender par chantier.

blender --background --threads 1 -noaudio --factory-startup --python-exit-code 1 \
    --python outils/plateau/friben_blender.py -- . ville ponts tour
"""
from importlib import import_module
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from ensembles_blender import SCENES

RECETTES = {
    "ville":"Friben008", "ponts":"PontsFriben", "tour":"TourFriben",
    "suruva":"SuruvaFriben", "mail":"MailFriben", "chateau":"ChateauFriben",
    "pres":"PresFriben", "rameaux":"RameauxFriben", "orients":"OrientsFriben",
    "geodes":"GeodesFriben"
}


def main():
    dossier, *cles = sys.argv[sys.argv.index("--")+1:]
    racine = Path(dossier).resolve()
    SCENES.update(dict.fromkeys(RECETTES.values(), "friben"))
    for cle in cles or RECETTES:
        import_module("friben_"+cle).construire(racine, RECETTES[cle])


if __name__=="__main__":
    main()
