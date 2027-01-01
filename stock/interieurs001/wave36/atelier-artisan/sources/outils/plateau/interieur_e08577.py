"""E08577 — Maison-atelier de préparation des petits pains à trois bosses ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E08577', 'entrance_id': '108577', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+13_+11', 'plan_x': '696.550000000', 'plan_z': '3142.840000000', 'game_x': '3530.550048828', 'game_y': '0.199999988', 'game_z': '2924.840087891', 'angle_rad': '-0.154810699', 'sx': '0.867777804', 'sy': '1.010225415', 'sz': '0.849137944', 'threshold_x': '3531.220416489', 'threshold_z': '2929.135680237', 'outward_x': '0.154193065', 'outward_z': '0.988040737', 'shell_width': '14.439822658', 'shell_depth': '8.695172547', 'ground_storey_height': '4.072218649', 'upper_storey_height': '3.141801041', 'storeys': '2', 'door_width': '1.961177837', 'door_height': '2.770038089', 'door_local_x': '0.000000000', 'door_local_z': '4.347586273', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=239
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
