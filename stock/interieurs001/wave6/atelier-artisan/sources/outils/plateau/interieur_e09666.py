"""E09666 — Fruits en brochettes séchées ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E09666', 'entrance_id': '109666', 'model': 'Rue5', 'bank': 'ville', 'role_hint': 'Fruit', 'roof': 'pots', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+12_+12', 'plan_x': '287.940000000', 'plan_z': '3301.790000000', 'game_x': '3121.939941406', 'game_y': '0.000000000', 'game_z': '3083.790039062', 'angle_rad': '-0.016929694', 'sx': '0.974444437', 'sy': '0.932992101', 'sz': '0.982758629', 'threshold_x': '3122.025122890', 'threshold_z': '3088.821042175', 'outward_x': '0.016928885', 'outward_z': '0.999856696', 'shell_width': '16.214755430', 'shell_depth': '10.063448357', 'ground_storey_height': '3.676921869', 'upper_storey_height': '2.901605433', 'storeys': '2', 'door_width': '1.810517764', 'door_height': '2.490155917', 'door_local_x': '0.000000000', 'door_local_z': '5.031724178', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=371
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
