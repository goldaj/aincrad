"""E09754 — Atelier des corbeilles de réparation domestique ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E09754', 'entrance_id': '109754', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+01_+12', 'plan_x': '-2508.710000000', 'plan_z': '3315.900000000', 'game_x': '325.290008545', 'game_y': '-0.020000000', 'game_z': '3097.899902344', 'angle_rad': '0.376991130', 'sx': '1.406111060', 'sy': '0.996732831', 'sz': '1.204310324', 'threshold_x': '323.020127106', 'threshold_z': '3103.632968140', 'outward_x': '-0.368124564', 'outward_z': '0.929776481', 'shell_width': '23.397688035', 'shell_depth': '12.332137717', 'ground_storey_height': '3.724790589', 'upper_storey_height': '3.099839104', 'storeys': '3', 'door_width': '3.177810995', 'door_height': '2.733041423', 'door_local_x': '0.000000000', 'door_local_z': '6.166068859', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=362
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
