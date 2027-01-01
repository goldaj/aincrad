"""E09101 — Maison-atelier de maquettes de petits moulins à deux galeries ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E09101', 'entrance_id': '109101', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+11', 'plan_x': '-921.610000000', 'plan_z': '3222.530000000', 'game_x': '1912.390014648', 'game_y': '0.099999994', 'game_z': '3004.530029297', 'angle_rad': '-2.613630532', 'sx': '1.047222240', 'sy': '0.993538857', 'sz': '1.235344852', 'threshold_x': '1915.576367798', 'threshold_z': '2999.066299438', 'outward_x': '0.503773997', 'outward_z': '-0.863835494', 'shell_width': '17.425778070', 'shell_depth': '12.649931282', 'ground_storey_height': '3.712854707', 'upper_storey_height': '3.089905844', 'storeys': '3', 'door_width': '2.366722262', 'door_height': '2.724283545', 'door_local_x': '0.000000000', 'door_local_z': '6.324965641', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=355
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
