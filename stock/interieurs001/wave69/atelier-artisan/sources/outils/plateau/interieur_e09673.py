"""E09673 — Maison-atelier de plateaux de collation avec coupe et deux pains ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E09673', 'entrance_id': '109673', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+12', 'plan_x': '1125.990000000', 'plan_z': '3303.610000000', 'game_x': '3959.989990234', 'game_y': '-0.002440000', 'game_z': '3085.610107422', 'angle_rad': '2.564761371', 'sx': '1.246666699', 'sy': '1.086100578', 'sz': '0.844827590', 'threshold_x': '3957.630979919', 'threshold_z': '3081.984480591', 'outward_x': '-0.545370676', 'outward_z': '-0.838194981', 'shell_width': '20.744533876', 'shell_depth': '8.651034524', 'ground_storey_height': '4.058757861', 'upper_storey_height': '3.377772799', 'storeys': '3', 'door_width': '2.817466740', 'door_height': '2.978087786', 'door_local_x': '0.000000000', 'door_local_z': '4.325517262', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=378
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
