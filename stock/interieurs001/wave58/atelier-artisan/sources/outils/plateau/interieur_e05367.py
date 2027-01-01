"""E05367 — Maison-atelier de coffrets à charnières et petite poignée ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E05367', 'entrance_id': '105367', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+09', 'plan_x': '1109.180000000', 'plan_z': '2591.810000000', 'game_x': '3943.179931641', 'game_y': '0.879999995', 'game_z': '2373.810058594', 'angle_rad': '-0.079587017', 'sx': '0.893888892', 'sy': '1.014046073', 'sz': '0.911206884', 'threshold_x': '3943.550843391', 'threshold_z': '2378.460670166', 'outward_x': '0.079503025', 'outward_z': '0.996834625', 'shell_width': '14.874311171', 'shell_depth': '9.330758495', 'ground_storey_height': '3.882782413', 'upper_storey_height': '3.153683287', 'storeys': '2', 'door_width': '2.020188897', 'door_height': '2.780514332', 'door_local_x': '0.000000000', 'door_local_z': '4.665379247', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=43
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
