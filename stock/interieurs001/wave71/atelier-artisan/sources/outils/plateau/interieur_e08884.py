"""E08884 — Maison-atelier de boîtes à laine et petit peigne double ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E08884', 'entrance_id': '108884', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+11', 'plan_x': '-1838.670000000', 'plan_z': '3190.670000000', 'game_x': '995.330017090', 'game_y': '0.139320001', 'game_z': '2972.669921875', 'angle_rad': '-2.522000748', 'sx': '1.324444453', 'sy': '1.037375927', 'sz': '1.181034494', 'threshold_x': '998.841467896', 'threshold_z': '2967.747049561', 'outward_x': '0.580702973', 'outward_z': '-0.814115506', 'shell_width': '22.038755699', 'shell_depth': '12.093793216', 'ground_storey_height': '3.876673839', 'upper_storey_height': '3.226239133', 'storeys': '3', 'door_width': '2.993244464', 'door_height': '2.844484792', 'door_local_x': '0.000000000', 'door_local_z': '6.046896608', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=343
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
