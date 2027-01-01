"""E07364 — Maison-atelier de préparation des plis à tampon de cire ovale ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E07364', 'entrance_id': '107364', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+10', 'plan_x': '-1747.300000000', 'plan_z': '2926.350000000', 'game_x': '1086.699951172', 'game_y': '0.459999979', 'game_z': '2708.350097656', 'angle_rad': '0.593411962', 'sx': '1.123888912', 'sy': '1.029732227', 'sz': '1.063793106', 'threshold_x': '1083.654239502', 'threshold_z': '2712.865550842', 'outward_x': '-0.559192917', 'outward_z': '0.829037564', 'shell_width': '18.701511494', 'shell_depth': '10.893241400', 'ground_storey_height': '3.848109334', 'upper_storey_height': '3.202467227', 'storeys': '3', 'door_width': '2.539988941', 'door_height': '2.823525767', 'door_local_x': '0.000000000', 'door_local_z': '5.446620700', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=232
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
