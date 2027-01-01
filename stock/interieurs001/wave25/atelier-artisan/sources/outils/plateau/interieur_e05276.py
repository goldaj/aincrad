"""E05276 — Maison-atelier de tournage de supports de bobine à pied large ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E05276', 'entrance_id': '105276', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+09', 'plan_x': '-2110.570000000', 'plan_z': '2577.730000000', 'game_x': '723.429992676', 'game_y': '0.891079962', 'game_z': '2359.729980469', 'angle_rad': '-2.521651736', 'sx': '1.442777812', 'sy': '1.111549854', 'sz': '0.843965532', 'threshold_x': '725.940498047', 'threshold_z': '2356.212979126', 'outward_x': '0.580987074', 'outward_z': '-0.813912784', 'shell_width': '24.007822797', 'shell_depth': '8.642207048', 'ground_storey_height': '4.153861805', 'upper_storey_height': '3.456920047', 'storeys': '3', 'door_width': '3.260677856', 'door_height': '3.047869700', 'door_local_x': '0.000000000', 'door_local_z': '4.321103524', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=49
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
