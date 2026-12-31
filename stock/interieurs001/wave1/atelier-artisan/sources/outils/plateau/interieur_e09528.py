"""E09528 — Cadres du vieux port ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E09528', 'entrance_id': '109528', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+20_+11', 'plan_x': '2409.630000000', 'plan_z': '3282.450000000', 'game_x': '5243.629882812', 'game_y': '0.020000000', 'game_z': '3064.449951172', 'angle_rad': '-2.491457531', 'sx': '1.257777771', 'sy': '1.108552217', 'sz': '0.818103440', 'threshold_x': '5246.165271454', 'threshold_z': '3061.115745850', 'outward_x': '0.605293969', 'outward_z': '-0.796002017', 'shell_width': '20.929422115', 'shell_depth': '8.377379231', 'ground_storey_height': '4.244646441', 'upper_storey_height': '3.447597396', 'storeys': '2', 'door_width': '2.842577763', 'door_height': '3.039650180', 'door_local_x': '0.000000000', 'door_local_z': '4.188689615', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=330
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
