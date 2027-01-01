"""E08271 — Maison-atelier de plateaux avec coupe à deux tranches épaisses ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E08271', 'entrance_id': '108271', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+19_+11', 'plan_x': '2112.440000000', 'plan_z': '3091.590000000', 'game_x': '4946.439941406', 'game_y': '0.259999990', 'game_z': '2873.590087891', 'angle_rad': '2.698453543', 'sx': '0.706111097', 'sy': '1.033067465', 'sz': '0.876724139', 'threshold_x': '4944.515233307', 'threshold_z': '2869.534835510', 'outward_x': '-0.428777478', 'outward_z': '-0.903410136', 'shell_width': '11.749688649', 'shell_depth': '8.977655181', 'ground_storey_height': '3.709745266', 'upper_storey_height': '3.212839816', 'storeys': '3', 'door_width': '1.595811079', 'door_height': '2.832670989', 'door_local_x': '0.000000000', 'door_local_z': '4.488827590', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=246
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
