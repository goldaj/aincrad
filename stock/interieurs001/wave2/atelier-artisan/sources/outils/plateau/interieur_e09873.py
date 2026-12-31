"""E09873 — Farines du matin ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E09873', 'entrance_id': '109873', 'model': 'Rue1', 'bank': 'ville', 'role_hint': 'Pain', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+12', 'plan_x': '-857.970000000', 'plan_z': '3334.850000000', 'game_x': '1976.030029297', 'game_y': '-0.047399998', 'game_z': '3116.850097656', 'angle_rad': '0.321315122', 'sx': '1.209444446', 'sy': '1.069286585', 'sz': '1.074137965', 'threshold_x': '1974.293179474', 'threshold_z': '3122.068220215', 'outward_x': '-0.315814649', 'outward_z': '0.948820904', 'shell_width': '20.125155576', 'shell_depth': '10.999172759', 'ground_storey_height': '3.998062541', 'upper_storey_height': '3.325481279', 'storeys': '3', 'door_width': '2.247147780', 'door_height': '2.853925895', 'door_local_x': '0.000000000', 'door_local_z': '5.499586379', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=384
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
