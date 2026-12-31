"""E05482 — Cadrans de voyage pliants ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E05482', 'entrance_id': '105482', 'model': 'Rue0', 'bank': 'ville', 'role_hint': 'Cadran', 'roof': 'ardoise', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+09', 'plan_x': '-1315.370000000', 'plan_z': '2611.010000000', 'game_x': '1518.630004883', 'game_y': '0.857959986', 'game_z': '2393.010009766', 'angle_rad': '0.402123867', 'sx': '1.092777785', 'sy': '1.025950670', 'sz': '0.903448261', 'threshold_x': '1516.819645233', 'threshold_z': '2397.266684875', 'outward_x': '-0.391373674', 'outward_z': '0.920231844', 'shell_width': '18.183822336', 'shell_depth': '9.251310189', 'ground_storey_height': '4.083283668', 'upper_storey_height': '3.190706584', 'storeys': '2', 'door_width': '2.030381124', 'door_height': '2.738262339', 'door_local_x': '0.000000000', 'door_local_z': '4.625655094', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=61
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
