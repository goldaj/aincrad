"""E08079 — Atelier des petits pains en grappe ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E08079', 'entrance_id': '108079', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+11', 'plan_x': '-1056.220000000', 'plan_z': '3058.760000000', 'game_x': '1777.780029297', 'game_y': '0.299999982', 'game_z': '2840.760009766', 'angle_rad': '3.045250476', 'sx': '0.856111083', 'sy': '0.922991991', 'sz': '1.021551731', 'threshold_x': '1777.276905670', 'threshold_z': '2835.553919678', 'outward_x': '-0.096193209', 'outward_z': '-0.995362681', 'shell_width': '14.245688420', 'shell_depth': '10.460689726', 'ground_storey_height': '3.314464240', 'upper_storey_height': '2.870505092', 'storeys': '3', 'door_width': '1.934811047', 'door_height': '2.530844039', 'door_local_x': '0.000000000', 'door_local_z': '5.230344863', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=226
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
