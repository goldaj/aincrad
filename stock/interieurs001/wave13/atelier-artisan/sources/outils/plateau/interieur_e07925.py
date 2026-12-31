"""E07925 — Atelier des coupelles à semences triées ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E07925', 'entrance_id': '107925', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+10', 'plan_x': '936.810000000', 'plan_z': '3028.450000000', 'game_x': '3770.810058594', 'game_y': '0.329999983', 'game_z': '2810.449951172', 'angle_rad': '-0.149225650', 'sx': '0.993333315', 'sy': '1.054010630', 'sz': '0.972413782', 'threshold_x': '3771.550262756', 'threshold_z': '2815.373378296', 'outward_x': '0.148672433', 'outward_z': '0.988886499', 'shell_width': '16.529066358', 'shell_depth': '9.957517130', 'ground_storey_height': '3.938837723', 'upper_storey_height': '3.277973058', 'storeys': '3', 'door_width': '2.244933291', 'door_height': '2.890097147', 'door_local_x': '0.000000000', 'door_local_z': '4.978758565', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=233
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
