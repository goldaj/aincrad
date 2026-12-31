"""E08549 — Brioches des haltes ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E08549', 'entrance_id': '108549', 'model': 'Rue1', 'bank': 'ville', 'role_hint': 'Pain', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+16_+11', 'plan_x': '1313.820000000', 'plan_z': '3138.340000000', 'game_x': '4147.819824219', 'game_y': '0.199999988', 'game_z': '2920.340087891', 'angle_rad': '2.940879779', 'sx': '1.085555515', 'sy': '1.081516385', 'sz': '1.045689713', 'threshold_x': '4146.752422028', 'threshold_z': '2915.093638306', 'outward_x': '-0.199367945', 'outward_z': '-0.979924703', 'shell_width': '18.063643764', 'shell_depth': '10.707862660', 'ground_storey_height': '4.043789764', 'upper_storey_height': '3.363515958', 'storeys': '3', 'door_width': '2.016962146', 'door_height': '2.886567232', 'door_local_x': '0.000000000', 'door_local_z': '5.353931330', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=233
ROLE_INDEX=31
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
