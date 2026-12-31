"""E09741 — Atelier des porte-serviettes ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E09741', 'entrance_id': '109741', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+12', 'plan_x': '-1776.180000000', 'plan_z': '3313.410000000', 'game_x': '1057.819946289', 'game_y': '-0.011640000', 'game_z': '3095.409912109', 'angle_rad': '-0.557981730', 'sx': '1.011111122', 'sy': '0.979223192', 'sz': '1.069827588', 'threshold_x': '1060.720155640', 'threshold_z': '3100.056629333', 'outward_x': '0.529475128', 'outward_z': '0.848325462', 'shell_width': '16.824889076', 'shell_depth': '10.955034503', 'ground_storey_height': '3.947248686', 'upper_storey_height': '3.045384126', 'storeys': '2', 'door_width': '2.285111137', 'door_height': '2.685029992', 'door_local_x': '0.000000000', 'door_local_z': '5.477517251', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=360
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
