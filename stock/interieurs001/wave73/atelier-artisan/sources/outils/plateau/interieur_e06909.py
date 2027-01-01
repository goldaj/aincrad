"""E06909 — Maison-atelier de cadres à tissage à deux bandes en chevrons opposés ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E06909', 'entrance_id': '106909', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+10', 'plan_x': '954.090000000', 'plan_z': '2846.620000000', 'game_x': '3788.090087891', 'game_y': '0.560000002', 'game_z': '2628.620117188', 'angle_rad': '3.014358147', 'sx': '0.804444447', 'sy': '1.118070483', 'sz': '1.045689652', 'threshold_x': '3787.410719604', 'threshold_z': '2623.309464111', 'outward_x': '-0.126891492', 'outward_z': '-0.991916604', 'shell_width': '13.385955598', 'shell_depth': '10.707862039', 'ground_storey_height': '4.014991105', 'upper_storey_height': '3.477199203', 'storeys': '3', 'door_width': '1.818044450', 'door_height': '3.065749265', 'door_local_x': '0.000000000', 'door_local_z': '5.353931020', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=132
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
