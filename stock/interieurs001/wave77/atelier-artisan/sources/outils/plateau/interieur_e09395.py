"""E09395 — Maison-atelier de figurines de renards couchés à queue arrondie ; invention non canonique, recette métier v77."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v77 import construire_candidat,run
ROW={'origin': 'E09395', 'entrance_id': '109395', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+11', 'plan_x': '-2046.420000000', 'plan_z': '3263.970000000', 'game_x': '787.580017090', 'game_y': '0.046119999', 'game_z': '3045.969970703', 'angle_rad': '2.577502257', 'sx': '1.062777759', 'sy': '1.106867790', 'sz': '1.162931049', 'threshold_x': '784.396615906', 'threshold_z': '3040.938217773', 'outward_x': '-0.534647354', 'outward_z': '-0.845075267', 'shell_width': '17.684621910', 'shell_depth': '11.908413940', 'ground_storey_height': '3.974762235', 'upper_storey_height': '3.442358828', 'storeys': '3', 'door_width': '2.401877735', 'door_height': '3.035031481', 'door_local_x': '0.000000000', 'door_local_z': '5.954206970', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=281
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
