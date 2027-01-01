"""E05841 — Maison-atelier de tasses à anse haute en arche ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E05841', 'entrance_id': '105841', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+09', 'plan_x': '756.130000000', 'plan_z': '2669.310000000', 'game_x': '3590.129882812', 'game_y': '0.779999971', 'game_z': '2451.310058594', 'angle_rad': '2.605252971', 'sx': '1.053333341', 'sy': '1.090637445', 'sz': '1.096551707', 'threshold_x': '3587.260991516', 'threshold_z': '2446.484053040', 'outward_x': '-0.510993068', 'outward_z': '-0.859584833', 'shell_width': '17.527466789', 'shell_depth': '11.228689484', 'ground_storey_height': '3.916479067', 'upper_storey_height': '3.391882455', 'storeys': '3', 'door_width': '2.380533350', 'door_height': '2.990527875', 'door_local_x': '0.000000000', 'door_local_z': '5.614344742', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=98
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
