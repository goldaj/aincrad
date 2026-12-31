"""E08053 — Atelier des boîtes à fruits sucrés ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E08053', 'entrance_id': '108053', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+11', 'plan_x': '1014.500000000', 'plan_z': '3052.740000000', 'game_x': '3848.500000000', 'game_y': '0.310000002', 'game_z': '2834.739990234', 'angle_rad': '-0.165282683', 'sx': '1.238888849', 'sy': '0.974708200', 'sz': '0.990517240', 'threshold_x': '3849.334411316', 'threshold_z': '2839.742324219', 'outward_x': '0.164531169', 'outward_z': '0.986371885', 'shell_width': '20.615110450', 'shell_depth': '10.142896536', 'ground_storey_height': '3.732157696', 'upper_storey_height': '3.031342500', 'storeys': '2', 'door_width': '2.799888799', 'door_height': '2.672649883', 'door_local_x': '0.000000000', 'door_local_z': '5.071448268', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=200
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
