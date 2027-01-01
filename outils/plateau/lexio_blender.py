"""Rebâtir les volumes du 007 avec une source Blender par chantier.

blender --background --threads 1 -noaudio --factory-startup --python-exit-code 1 \
    --python outils/plateau/lexio_blender.py -- . seuil ville
"""
from importlib import import_module
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ensembles_blender import SCENES

RECETTES = {
    "ville":"VilleLexio", "seuil":"SeuilLexio", "seuil_verdia":"VerdiaLexio",
    "harin":"HarinLexio", "volupta":"VoluptaLexio", "casino":"CasinoLexio",
    "ponts":"PontsLexio", "tripla":"TriplaLexio", "tour":"TourLexio",
    "pramio":"PramioLexio", "salines":"SalinesLexio", "vents":"VentsLexio"
}


def main():
    dossier, *cles = sys.argv[sys.argv.index("--")+1:]
    racine = Path(dossier).resolve()
    SCENES.update(dict.fromkeys(RECETTES.values(), "lexio"))
    for cle in cles or RECETTES:
        import_module("lexio_"+cle).construire(racine, RECETTES[cle])


if __name__=="__main__":
    main()
