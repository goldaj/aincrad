"""E07119 — Sirops des vergers ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E07119', 'entrance_id': '107119', 'model': 'Rue5', 'bank': 'ville', 'role_hint': 'Fruit', 'roof': 'pots', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+12_+10', 'plan_x': '303.940000000', 'plan_z': '2883.570000000', 'game_x': '3137.939941406', 'game_y': '0.517719984', 'game_z': '2665.570068359', 'angle_rad': '2.683792796', 'sx': '1.417777739', 'sy': '1.037677526', 'sz': '1.052586191', 'threshold_x': '3135.558028259', 'threshold_z': '2660.735773010', 'outward_x': '-0.441975591', 'outward_z': '-0.897027077', 'shell_width': '23.591821570', 'shell_depth': '10.778482595', 'ground_storey_height': '4.089487132', 'upper_storey_height': '3.227177107', 'storeys': '2', 'door_width': '2.634231038', 'door_height': '2.769561318', 'door_local_x': '0.000000000', 'door_local_z': '5.389241297', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=225
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
