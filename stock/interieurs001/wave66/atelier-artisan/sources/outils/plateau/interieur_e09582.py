"""E09582 — Maison-atelier de boîtes à laine et aiguille à bout rond ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E09582', 'entrance_id': '109582', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+00_+11', 'plan_x': '-2582.540000000', 'plan_z': '3289.670000000', 'game_x': '251.460006714', 'game_y': '0.010000000', 'game_z': '3071.669921875', 'angle_rad': '0.503527471', 'sx': '1.292222213', 'sy': '1.023976922', 'sz': '0.998275842', 'threshold_x': '248.993772888', 'threshold_z': '3076.146725769', 'outward_x': '-0.482518197', 'outward_z': '0.875885946', 'shell_width': '21.502577628', 'shell_depth': '10.222344621', 'ground_storey_height': '3.826601758', 'upper_storey_height': '3.184568228', 'storeys': '3', 'door_width': '2.920422202', 'door_height': '2.807744720', 'door_local_x': '0.000000000', 'door_local_z': '5.111172311', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=362
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
