"""E09033 — Atelier des couvertures de tablette à coins ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E09033', 'entrance_id': '109033', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+11', 'plan_x': '1121.620000000', 'plan_z': '3212.980000000', 'game_x': '3955.620117188', 'game_y': '0.109999999', 'game_z': '2994.979980469', 'angle_rad': '2.616248531', 'sx': '1.336666650', 'sy': '1.079898477', 'sz': '0.895689649', 'threshold_x': '3953.320223541', 'threshold_z': '2991.012455750', 'outward_x': '-0.501510753', 'outward_z': '-0.865151412', 'shell_width': '22.242133049', 'shell_depth': '9.171862010', 'ground_storey_height': '3.877915429', 'upper_storey_height': '3.358484262', 'storeys': '3', 'door_width': '3.020866628', 'door_height': '2.961081623', 'door_local_x': '0.000000000', 'door_local_z': '4.585931005', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=265
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
