"""E08485 — Maison-atelier de pochettes à insert en demi-cercle et grain ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E08485', 'entrance_id': '108485', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+11', 'plan_x': '-867.000000000', 'plan_z': '3128.440000000', 'game_x': '1967.000000000', 'game_y': '0.209999993', 'game_z': '2910.439941406', 'angle_rad': '0.463210392', 'sx': '0.816111119', 'sy': '1.005109549', 'sz': '0.893103432', 'threshold_x': '1964.956819458', 'threshold_z': '2914.530773010', 'outward_x': '-0.446822494', 'outward_z': '0.894622635', 'shell_width': '13.580089025', 'shell_depth': '9.145379148', 'ground_storey_height': '3.609348389', 'upper_storey_height': '3.125890696', 'storeys': '3', 'door_width': '1.844411130', 'door_height': '2.756010382', 'door_local_x': '0.000000000', 'door_local_z': '4.572689574', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=288
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
