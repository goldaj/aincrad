"""E05664 — Atelier des fermoirs de coffrets ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E05664', 'entrance_id': '105664', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+09', 'plan_x': '-2308.130000000', 'plan_z': '2640.120000000', 'game_x': '525.869995117', 'game_y': '0.819999993', 'game_z': '2422.120117188', 'angle_rad': '0.305956216', 'sx': '1.404999968', 'sy': '1.022131443', 'sz': '1.137068930', 'threshold_x': '524.116441193', 'threshold_z': '2427.671542358', 'outward_x': '-0.301205122', 'outward_z': '0.953559371', 'shell_width': '23.379199464', 'shell_depth': '11.643585838', 'ground_storey_height': '3.670474012', 'upper_storey_height': '3.178828788', 'storeys': '3', 'door_width': '3.175299927', 'door_height': '2.802684417', 'door_local_x': '0.000000000', 'door_local_z': '5.821792919', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=82
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
