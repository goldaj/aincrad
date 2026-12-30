"""Générer les scènes éditables du 005 dans une instance Blender sans écran."""
from importlib import import_module
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from ateliers_005 import SCENES_005, module
from ensembles_blender import SCENES


def main():
    args=sys.argv[sys.argv.index("--")+1:]
    racine=Path(args[0]).resolve()
    SCENES.update(dict.fromkeys(SCENES_005.values(),"karluin"))
    for cle in args[1:]:
        recette=import_module(module(cle))
        recette.construire(racine,SCENES_005[cle])


if __name__=="__main__":
    main()
