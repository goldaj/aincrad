"""E05192 — Maison-atelier de tournage de supports de petits encriers ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E05192', 'entrance_id': '105192', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+09', 'plan_x': '-745.720000000', 'plan_z': '2564.550000000', 'game_x': '2088.280029297', 'game_y': '0.913799942', 'game_z': '2346.550048828', 'angle_rad': '-2.781007624', 'sx': '0.902777784', 'sy': '1.113905430', 'sz': '1.229310368', 'threshold_x': '2090.500713348', 'threshold_z': '2340.660747681', 'outward_x': '0.352821700', 'outward_z': '-0.935690573', 'shell_width': '15.022222322', 'shell_depth': '12.588138172', 'ground_storey_height': '4.162664591', 'upper_storey_height': '3.464245887', 'storeys': '3', 'door_width': '2.040277791', 'door_height': '3.054328689', 'door_local_x': '0.000000000', 'door_local_z': '6.294069086', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=62
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
