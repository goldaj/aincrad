"""E09289 — Atelier des petites boîtes de brosses personnelles ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E09289', 'entrance_id': '109289', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+19_+11', 'plan_x': '2130.820000000', 'plan_z': '3249.300000000', 'game_x': '4964.819824219', 'game_y': '0.059999999', 'game_z': '3031.300048828', 'angle_rad': '-0.514872131', 'sx': '1.333333380', 'sy': '1.119973302', 'sz': '1.177586244', 'threshold_x': '4967.788764648', 'threshold_z': '3036.547633667', 'outward_x': '0.492423562', 'outward_z': '0.870355695', 'shell_width': '22.186667441', 'shell_depth': '12.058483141', 'ground_storey_height': '4.185340229', 'upper_storey_height': '3.483116969', 'storeys': '3', 'door_width': '3.013333438', 'door_height': '3.070966794', 'door_local_x': '0.000000000', 'door_local_z': '6.029241571', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=371
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
