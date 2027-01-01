"""Construire les sources éditables du 006 depuis Blender sans écran.

blender --background --threads 1 -noaudio --factory-startup --python-exit-code 1 \
    --python outils/plateau/stachion_blender.py -- . seuil place sylve
"""
from importlib import import_module
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ensembles_blender import SCENES  # noqa: E402

RECETTES = {"seuil": "SeuilStachion", "place": "PlaceStachion", "sylve": "SylveStachion", "rues": "RuesStachion",
            "residence": "ResidenceStachion",
            "auberge": "AubergeStachion",
            "cascade": "CascadeStachion",
            "suribus": "SuribusStachion",
            "detour": "DetourStachion",
            "quais": "QuaisStachion",
            "abords": "AbordsStachion",
            "aralo": "AraloStachion",
            "tour": "TourDesDunes",
            "galey": "GaleyStachion",
            "goskai": "GoskaiStachion",
            "galeries": "GaleriesStachion",
            "jardins": "JardinsStachion",
            "marais": "MaraisStachion",
            "talpha": "TalphaStachion",
            "relais": "RelaisStachion",
            "strates": "StratesStachion",
            "damier": "DamierStachion"}


def main():
    dossier, *cles = sys.argv[sys.argv.index("--")+1:]
    racine = Path(dossier).resolve()
    SCENES.update(dict.fromkeys(RECETTES.values(), "stachion"))
    for cle in cles or RECETTES:
        import_module("stachion_"+cle).construire(racine, RECETTES[cle])


if __name__ == "__main__":
    main()
