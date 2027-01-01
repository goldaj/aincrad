"""E06029 — Maison-atelier de glaçage de vases à lèvres hautes ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E06029', 'entrance_id': '106029', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+09', 'plan_x': '-974.220000000', 'plan_z': '2699.820000000', 'game_x': '1859.780029297', 'game_y': '0.740000010', 'game_z': '2481.820068359', 'angle_rad': '2.402794799', 'sx': '1.181111123', 'sy': '1.087994814', 'sz': '0.833620702', 'threshold_x': '1856.905866394', 'threshold_z': '2478.664725342', 'outward_x': '-0.673399678', 'outward_z': '-0.739278617', 'shell_width': '19.653689079', 'shell_depth': '8.536275991', 'ground_storey_height': '4.065836620', 'upper_storey_height': '3.383663871', 'storeys': '3', 'door_width': '2.669311137', 'door_height': '2.983281780', 'door_local_x': '0.000000000', 'door_local_z': '4.268137996', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=81
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
