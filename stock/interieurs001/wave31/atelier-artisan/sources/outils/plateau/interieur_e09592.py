"""E09592 — Maison-atelier de montage des supports de linge et petite coupe ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E09592', 'entrance_id': '109592', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+12', 'plan_x': '-955.860000000', 'plan_z': '3292.130000000', 'game_x': '1878.140014648', 'game_y': '0.010000000', 'game_z': '3074.129882812', 'angle_rad': '-2.663721499', 'sx': '0.940555537', 'sy': '1.022923112', 'sz': '0.978448272', 'threshold_x': '1880.443904266', 'threshold_z': '3069.681429443', 'outward_x': '0.459889856', 'outward_z': '-0.887975968', 'shell_width': '15.650844129', 'shell_depth': '10.019310305', 'ground_storey_height': '3.822663669', 'upper_storey_height': '3.181290878', 'storeys': '3', 'door_width': '2.125655513', 'door_height': '2.804855173', 'door_local_x': '0.000000000', 'door_local_z': '5.009655153', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=394
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
