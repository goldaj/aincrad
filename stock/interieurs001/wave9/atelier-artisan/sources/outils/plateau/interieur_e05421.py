"""E05421 — Atelier des pilons de mortier ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E05421', 'entrance_id': '105421', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+09', 'plan_x': '-2174.980000000', 'plan_z': '2600.560000000', 'game_x': '659.020019531', 'game_y': '0.870000005', 'game_z': '2382.560058594', 'angle_rad': '0.588874072', 'sx': '0.937777802', 'sy': '1.068338513', 'sz': '0.969827580', 'threshold_x': '656.262046509', 'threshold_z': '2386.689216614', 'outward_x': '-0.555425091', 'outward_z': '0.831566575', 'shell_width': '15.604622619', 'shell_depth': '9.931034417', 'ground_storey_height': '4.090668168', 'upper_storey_height': '3.322532777', 'storeys': '2', 'door_width': '2.119377832', 'door_height': '2.929384204', 'door_local_x': '0.000000000', 'door_local_z': '4.965517208', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=97
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
