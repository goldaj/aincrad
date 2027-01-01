"""E08363 — Maison-atelier de pains ronds à trois rayons ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E08363', 'entrance_id': '108363', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+19_+11', 'plan_x': '2165.140000000', 'plan_z': '3108.250000000', 'game_x': '4999.140136719', 'game_y': '0.239999995', 'game_z': '2890.250000000', 'angle_rad': '-0.444011770', 'sx': '1.273333375', 'sy': '1.088289976', 'sz': '0.848275880', 'threshold_x': '5001.005814514', 'threshold_z': '2894.172039490', 'outward_x': '0.429565683', 'outward_z': '0.903035616', 'shell_width': '21.188267364', 'shell_depth': '8.686345007', 'ground_storey_height': '4.066939641', 'upper_storey_height': '3.384581826', 'storeys': '3', 'door_width': '2.877733428', 'door_height': '2.984091115', 'door_local_x': '0.000000000', 'door_local_z': '4.343172504', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=219
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
