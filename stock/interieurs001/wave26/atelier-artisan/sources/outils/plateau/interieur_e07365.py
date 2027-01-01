"""E07365 — Maison-atelier de préparation des petites nappes à franges ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E07365', 'entrance_id': '107365', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+10', 'plan_x': '-1928.480000000', 'plan_z': '2926.630000000', 'game_x': '905.520019531', 'game_y': '0.459999979', 'game_z': '2708.629882812', 'angle_rad': '2.889567107', 'sx': '0.876111108', 'sy': '1.128977418', 'sz': '1.073275828', 'threshold_x': '904.149710236', 'threshold_z': '2703.308306885', 'outward_x': '-0.249366028', 'outward_z': '-0.968409306', 'shell_width': '14.578488837', 'shell_depth': '10.990344475', 'ground_storey_height': '4.054157908', 'upper_storey_height': '3.511119770', 'storeys': '3', 'door_width': '1.980011104', 'door_height': '3.095656080', 'door_local_x': '0.000000000', 'door_local_z': '5.495172238', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=211
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
