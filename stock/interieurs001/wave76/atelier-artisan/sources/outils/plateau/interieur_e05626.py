"""E05626 — Maison-atelier de appliques à colonnette et deux bras asymétriques ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E05626', 'entrance_id': '105626', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+09', 'plan_x': '585.820000000', 'plan_z': '2633.850000000', 'game_x': '3419.820068359', 'game_y': '0.826600015', 'game_z': '2415.850097656', 'angle_rad': '0.740543218', 'sx': '1.206111107', 'sy': '1.108227253', 'sz': '1.052586203', 'threshold_x': '3416.184006653', 'threshold_z': '2419.827908325', 'outward_x': '-0.674688961', 'outward_z': '0.738102165', 'shell_width': '20.069688815', 'shell_depth': '10.778482723', 'ground_storey_height': '3.979644065', 'upper_storey_height': '3.446586757', 'storeys': '3', 'door_width': '2.725811101', 'door_height': '3.038759128', 'door_local_x': '0.000000000', 'door_local_z': '5.389241361', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=55
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
