"""E05553 — Thés des collines ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E05553', 'entrance_id': '105553', 'model': 'Rue7', 'bank': 'ville', 'role_hint': 'Epices', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+09', 'plan_x': '-1293.490000000', 'plan_z': '2620.830000000', 'game_x': '1540.510009766', 'game_y': '0.839999974', 'game_z': '2402.830078125', 'angle_rad': '0.505621883', 'sx': '1.099444430', 'sy': '1.002203703', 'sz': '1.057758608', 'threshold_x': '1537.886895142', 'threshold_z': '2407.568151245', 'outward_x': '-0.484351603', 'outward_z': '0.874873434', 'shell_width': '18.294755311', 'shell_depth': '10.831448144', 'ground_storey_height': '4.123066034', 'upper_storey_height': '3.116853516', 'storeys': '2', 'door_width': '2.042767750', 'door_height': '2.674881683', 'door_local_x': '0.000000000', 'door_local_z': '5.415724072', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=57
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
