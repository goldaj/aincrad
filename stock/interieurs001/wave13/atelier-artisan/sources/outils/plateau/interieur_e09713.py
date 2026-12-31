"""E09713 — Atelier des boîtes à tiroir pour bijoux ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E09713', 'entrance_id': '109713', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+19_+12', 'plan_x': '2172.220000000', 'plan_z': '3308.270000000', 'game_x': '5006.220214844', 'game_y': '-0.010000000', 'game_z': '3090.270019531', 'angle_rad': '2.736501760', 'sx': '1.423333370', 'sy': '1.067606568', 'sz': '1.209482740', 'threshold_x': '5003.779715881', 'threshold_z': '3084.578652344', 'outward_x': '-0.394102300', 'outward_z': '-0.919066579', 'shell_width': '23.684267283', 'shell_depth': '12.385103253', 'ground_storey_height': '4.087865550', 'upper_storey_height': '3.320256428', 'storeys': '2', 'door_width': '3.216733417', 'door_height': '2.927377210', 'door_local_x': '0.000000000', 'door_local_z': '6.192551627', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=310
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
