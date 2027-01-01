"""E05649 — Maison-atelier de glaçage de vases à nervures courtes ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E05649', 'entrance_id': '105649', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+09', 'plan_x': '-1704.370000000', 'plan_z': '2638.260000000', 'game_x': '1129.630004883', 'game_y': '0.819999993', 'game_z': '2420.260009766', 'angle_rad': '0.581194662', 'sx': '1.025555574', 'sy': '0.998951375', 'sz': '0.891379317', 'threshold_x': '1127.124340515', 'threshold_z': '2424.074519348', 'outward_x': '-0.549022836', 'outward_z': '0.835807350', 'shell_width': '17.065244749', 'shell_depth': '9.127724202', 'ground_storey_height': '4.026772995', 'upper_storey_height': '3.106738778', 'storeys': '2', 'door_width': '2.317755597', 'door_height': '2.739124672', 'door_local_x': '0.000000000', 'door_local_z': '4.563862101', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=89
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
