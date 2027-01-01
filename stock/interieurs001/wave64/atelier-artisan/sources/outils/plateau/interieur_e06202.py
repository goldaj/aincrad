"""E06202 — Maison-atelier de tasses à anses basses et bouton décoratif ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E06202', 'entrance_id': '106202', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+13_+09', 'plan_x': '500.590000000', 'plan_z': '2727.450000000', 'game_x': '3334.590087891', 'game_y': '0.709999979', 'game_z': '2509.449951172', 'angle_rad': '0.644026476', 'sx': '1.396111097', 'sy': '0.994189680', 'sz': '1.029310345', 'threshold_x': '3331.425831909', 'threshold_z': '2513.664344482', 'outward_x': '-0.600420211', 'outward_z': '0.799684669', 'shell_width': '23.231288652', 'shell_depth': '10.540137929', 'ground_storey_height': '3.715286833', 'upper_storey_height': '3.091929904', 'storeys': '3', 'door_width': '3.155211079', 'door_height': '2.726068102', 'door_local_x': '0.000000000', 'door_local_z': '5.270068965', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=168
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
