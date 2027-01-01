"""E09008 — Maison-atelier de finition des petites trousses à rabat décoré ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E09008', 'entrance_id': '109008', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+05_+11', 'plan_x': '-1459.390000000', 'plan_z': '3208.680000000', 'game_x': '1374.609985352', 'game_y': '0.109999999', 'game_z': '2990.679931641', 'angle_rad': '2.890090709', 'sx': '1.038888914', 'sy': '1.002245665', 'sz': '0.955172411', 'threshold_x': '1373.392945023', 'threshold_z': '2985.943304749', 'outward_x': '-0.248858932', 'outward_z': '-0.968539742', 'shell_width': '17.287111536', 'shell_depth': '9.780965490', 'ground_storey_height': '3.837598650', 'upper_storey_height': '3.116984017', 'storeys': '2', 'door_width': '2.347888947', 'door_height': '2.748157612', 'door_local_x': '0.000000000', 'door_local_z': '4.890482745', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=326
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
