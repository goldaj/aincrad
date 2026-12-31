"""E07334 — Atelier des couvertures matelassées ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E07334', 'entrance_id': '107334', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+16_+10', 'plan_x': '1429.420000000', 'plan_z': '2920.710000000', 'game_x': '4263.419921875', 'game_y': '0.469999999', 'game_z': '2702.709960938', 'angle_rad': '-0.252898222', 'sx': '1.183333333', 'sy': '1.083958507', 'sz': '1.046551699', 'threshold_x': '4264.760638885', 'threshold_z': '2707.897863770', 'outward_x': '0.250211039', 'outward_z': '0.968191322', 'shell_width': '19.690666657', 'shell_depth': '10.716689395', 'ground_storey_height': '3.892494997', 'upper_storey_height': '3.371110955', 'storeys': '3', 'door_width': '2.674333332', 'door_height': '2.972214225', 'door_local_x': '0.000000000', 'door_local_z': '5.358344697', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=158
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
