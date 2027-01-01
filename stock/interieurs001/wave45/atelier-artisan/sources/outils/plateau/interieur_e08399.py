"""E08399 — Maison-atelier de préparation des petits pains à double boule ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E08399', 'entrance_id': '108399', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+11', 'plan_x': '2482.770000000', 'plan_z': '3113.500000000', 'game_x': '5316.770019531', 'game_y': '0.229999989', 'game_z': '2895.500000000', 'angle_rad': '-2.491457496', 'sx': '1.238888871', 'sy': '1.101361752', 'sz': '1.025862082', 'threshold_x': '5319.949273987', 'threshold_z': '2891.319067993', 'outward_x': '0.605293997', 'outward_z': '-0.796001996', 'shell_width': '20.615110806', 'shell_depth': '10.504827717', 'ground_storey_height': '3.954990050', 'upper_storey_height': '3.425235047', 'storeys': '3', 'door_width': '2.799888847', 'door_height': '3.019933923', 'door_local_x': '0.000000000', 'door_local_z': '5.252413858', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=255
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
