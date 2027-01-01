"""E05279 — Maison-atelier de montage des anneaux de poignée de boîte ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E05279', 'entrance_id': '105279', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+09', 'plan_x': '-1814.780000000', 'plan_z': '2577.920000000', 'game_x': '1019.219970703', 'game_y': '0.890320003', 'game_z': '2359.919921875', 'angle_rad': '-2.530029292', 'sx': '1.086666687', 'sy': '1.008538961', 'sz': '1.216379291', 'threshold_x': '1022.795686340', 'threshold_z': '2354.820851135', 'outward_x': '0.574148166', 'outward_z': '-0.818751417', 'shell_width': '18.082133666', 'shell_depth': '12.455723942', 'ground_storey_height': '4.065420553', 'upper_storey_height': '3.136556170', 'storeys': '2', 'door_width': '2.455866712', 'door_height': '2.765413832', 'door_local_x': '0.000000000', 'door_local_z': '6.227861971', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=74
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
