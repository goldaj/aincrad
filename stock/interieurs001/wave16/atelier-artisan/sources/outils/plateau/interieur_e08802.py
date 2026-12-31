"""E08802 — Atelier des crémiers de petits pots à coulis ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E08802', 'entrance_id': '108802', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+11', 'plan_x': '2462.130000000', 'plan_z': '3177.200000000', 'game_x': '5296.129882812', 'game_y': '0.149999991', 'game_z': '2959.199951172', 'angle_rad': '-2.484476196', 'sx': '1.023333318', 'sy': '1.078484058', 'sz': '0.889655164', 'threshold_x': '5298.912263489', 'threshold_z': '2955.593471375', 'outward_x': '0.610836330', 'outward_z': '-0.791756893', 'shell_width': '17.028266417', 'shell_depth': '9.110068882', 'ground_storey_height': '4.129515460', 'upper_storey_height': '3.354085422', 'storeys': '2', 'door_width': '2.312733299', 'door_height': '2.957203288', 'door_local_x': '0.000000000', 'door_local_z': '4.555034441', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=292
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
