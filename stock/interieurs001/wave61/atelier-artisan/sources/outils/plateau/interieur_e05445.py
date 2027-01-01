"""E05445 — Maison-atelier de coffrets à tiroirs et bouton de façade ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E05445', 'entrance_id': '105445', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+09', 'plan_x': '-2137.770000000', 'plan_z': '2605.100000000', 'game_x': '696.229980469', 'game_y': '0.861599982', 'game_z': '2387.100097656', 'angle_rad': '-2.502976665', 'sx': '1.411111098', 'sy': '1.084465504', 'sz': '0.976724156', 'threshold_x': '699.210897522', 'threshold_z': '2383.084825439', 'outward_x': '0.596084760', 'outward_z': '-0.802921515', 'shell_width': '23.480888668', 'shell_depth': '10.001655354', 'ground_storey_height': '3.894315624', 'upper_storey_height': '3.372687716', 'storeys': '3', 'door_width': '3.189111081', 'door_height': '2.973604411', 'door_local_x': '0.000000000', 'door_local_z': '5.000827677', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=24
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
