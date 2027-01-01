"""E05416 — Maison-atelier de tournage de petites bobines à triple gorge ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E05416', 'entrance_id': '105416', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+09', 'plan_x': '545.470000000', 'plan_z': '2599.820000000', 'game_x': '3379.469970703', 'game_y': '0.870000005', 'game_z': '2381.820068359', 'angle_rad': '0.721519137', 'sx': '1.297222223', 'sy': '0.965909660', 'sz': '0.979310340', 'threshold_x': '3376.158047791', 'threshold_z': '2385.584647217', 'outward_x': '-0.660526007', 'outward_z': '0.750803166', 'shell_width': '21.585777785', 'shell_depth': '10.028137884', 'ground_storey_height': '3.609604399', 'upper_storey_height': '3.003979042', 'storeys': '3', 'door_width': '2.931722223', 'door_height': '2.648524287', 'door_local_x': '0.000000000', 'door_local_z': '5.014068942', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=103
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
