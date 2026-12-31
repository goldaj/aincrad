"""E05295 — Atelier des moulures de coffres ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E05295', 'entrance_id': '105295', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+09', 'plan_x': '-1340.060000000', 'plan_z': '2580.580000000', 'game_x': '1493.939941406', 'game_y': '0.889999986', 'game_z': '2362.580078125', 'angle_rad': '-2.780833085', 'sx': '0.696666638', 'sy': '1.067620397', 'sz': '0.985344847', 'threshold_x': '1495.720738525', 'threshold_z': '2357.859862061', 'outward_x': '0.352985009', 'outward_z': '-0.935628977', 'shell_width': '11.592532857', 'shell_depth': '10.089931234', 'ground_storey_height': '3.833824844', 'upper_storey_height': '3.320299433', 'storeys': '3', 'door_width': '1.574466602', 'door_height': '2.927415128', 'door_local_x': '0.000000000', 'door_local_z': '5.044965617', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=57
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
