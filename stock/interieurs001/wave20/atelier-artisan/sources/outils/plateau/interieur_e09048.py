"""E09048 — Atelier des bandes de protection de bagage ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E09048', 'entrance_id': '109048', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+11', 'plan_x': '-1159.880000000', 'plan_z': '3214.830000000', 'game_x': '1674.119995117', 'game_y': '0.102679998', 'game_z': '2996.830078125', 'angle_rad': '0.440172039', 'sx': '0.999999970', 'sy': '0.943749785', 'sz': '0.944827558', 'threshold_x': '1672.058752747', 'threshold_z': '3001.206475220', 'outward_x': '-0.426095111', 'outward_z': '0.904678372', 'shell_width': '16.639999502', 'shell_depth': '9.675034189', 'ground_storey_height': '3.804255385', 'upper_storey_height': '2.935061833', 'storeys': '2', 'door_width': '2.259999932', 'door_height': '2.587761912', 'door_local_x': '0.000000000', 'door_local_z': '4.837517095', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=269
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
