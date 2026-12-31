"""E06097 — Menuiserie du chêne ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E06097', 'entrance_id': '106097', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+09', 'plan_x': '1334.830000000', 'plan_z': '2710.110000000', 'game_x': '4168.830078125', 'game_y': '0.729999959', 'game_z': '2492.110107422', 'angle_rad': '3.066718031', 'sx': '0.939444472', 'sy': '1.010389328', 'sz': '0.808620708', 'threshold_x': '4168.520376415', 'threshold_z': '2487.981569214', 'outward_x': '-0.074804682', 'outward_z': '-0.997198205', 'shell_width': '15.632356018', 'shell_depth': '8.280276054', 'ground_storey_height': '3.775824919', 'upper_storey_height': '3.142310810', 'storeys': '3', 'door_width': '2.123144507', 'door_height': '2.770487537', 'door_local_x': '0.000000000', 'door_local_z': '4.140138027', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=182
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
