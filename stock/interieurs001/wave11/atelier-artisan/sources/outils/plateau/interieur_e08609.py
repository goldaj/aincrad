"""E08609 — Atelier des corbeilles de biscuits ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E08609', 'entrance_id': '108609', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+11', 'plan_x': '-1939.880000000', 'plan_z': '3148.070000000', 'game_x': '894.119995117', 'game_y': '0.189999998', 'game_z': '2930.070068359', 'angle_rad': '2.673146268', 'sx': '0.787222208', 'sy': '1.021346092', 'sz': '1.210344777', 'threshold_x': '891.322061768', 'threshold_z': '2924.540697021', 'outward_x': '-0.451500586', 'outward_z': '-0.892270822', 'shell_width': '13.099377537', 'shell_depth': '12.393930518', 'ground_storey_height': '3.910734187', 'upper_storey_height': '3.176386347', 'storeys': '2', 'door_width': '1.779122190', 'door_height': '2.800530985', 'door_local_x': '0.000000000', 'door_local_z': '6.196965259', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=282
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
