"""E05067 — Maison-atelier de montage de petits supports de plateaux à quatre pieds ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E05067', 'entrance_id': '105067', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+09_+09', 'plan_x': '-380.380000000', 'plan_z': '2544.640000000', 'game_x': '2453.620117188', 'game_y': '0.933440030', 'game_z': '2326.639892578', 'angle_rad': '-2.523222489', 'sx': '1.319444393', 'sy': '1.133008003', 'sz': '1.043965494', 'threshold_x': '2456.718715820', 'threshold_z': '2322.284572144', 'outward_x': '0.579707901', 'outward_z': '-0.814824367', 'shell_width': '21.955554695', 'shell_depth': '10.690206654', 'ground_storey_height': '4.068631740', 'upper_storey_height': '3.523654890', 'storeys': '3', 'door_width': '2.981944328', 'door_height': '3.106707945', 'door_local_x': '0.000000000', 'door_local_z': '5.345103327', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=23
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
