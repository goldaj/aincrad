"""E09818 — Maison-atelier de montage des plateaux de repas avec deux petits pains ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E09818', 'entrance_id': '109818', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+12', 'plan_x': '-1024.810000000', 'plan_z': '3325.340000000', 'game_x': '1809.189941406', 'game_y': '-0.029999999', 'game_z': '3107.340087891', 'angle_rad': '2.814692481', 'sx': '0.948333337', 'sy': '1.034252763', 'sz': '0.978448262', 'threshold_x': '1807.581296539', 'threshold_z': '3102.595732727', 'outward_x': '-0.321108908', 'outward_z': '-0.947042274', 'shell_width': '15.780266735', 'shell_depth': '10.019310201', 'ground_storey_height': '3.960153829', 'upper_storey_height': '3.216526092', 'storeys': '2', 'door_width': '2.143233343', 'door_height': '2.835921076', 'door_local_x': '0.000000000', 'door_local_z': '5.009655101', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=329
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
