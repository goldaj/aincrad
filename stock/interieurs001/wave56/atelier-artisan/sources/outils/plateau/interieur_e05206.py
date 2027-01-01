"""E05206 — Maison-atelier de plaques à relief en éventail ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E05206', 'entrance_id': '105206', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+10_+09', 'plan_x': '-172.200000000', 'plan_z': '2566.790000000', 'game_x': '2661.800048828', 'game_y': '0.909999967', 'game_z': '2348.790039062', 'angle_rad': '0.577529458', 'sx': '0.969999997', 'sy': '1.064512968', 'sz': '0.923275877', 'threshold_x': '2659.219221802', 'threshold_z': '2352.750530396', 'outward_x': '-0.545955751', 'outward_z': '0.837814012', 'shell_width': '16.140799948', 'shell_depth': '9.454344978', 'ground_storey_height': '4.076020155', 'upper_storey_height': '3.310635331', 'storeys': '2', 'door_width': '2.192199993', 'door_height': '2.918894558', 'door_local_x': '0.000000000', 'door_local_z': '4.727172489', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=109
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
