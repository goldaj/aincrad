"""E05062 — Maison-atelier de tournage des boutons de coffret galbés ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E05062', 'entrance_id': '105062', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+09_+09', 'plan_x': '-510.170000000', 'plan_z': '2544.200000000', 'game_x': '2323.830078125', 'game_y': '0.935199976', 'game_z': '2326.199951172', 'angle_rad': '0.682598257', 'sx': '0.713333333', 'sy': '1.072495699', 'sz': '0.820689650', 'threshold_x': '2321.179452820', 'threshold_z': '2329.460382080', 'outward_x': '-0.630811233', 'outward_z': '0.775936330', 'shell_width': '11.869866660', 'shell_depth': '8.403862021', 'ground_storey_height': '4.007916427', 'upper_storey_height': '3.335461624', 'storeys': '3', 'door_width': '1.612133332', 'door_height': '2.940783206', 'door_local_x': '0.000000000', 'door_local_z': '4.201931010', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=29
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
