"""E08562 — Fruits secs du passage ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E08562', 'entrance_id': '108562', 'model': 'Rue5', 'bank': 'ville', 'role_hint': 'Fruit', 'roof': 'pots', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+09_+11', 'plan_x': '-361.980000000', 'plan_z': '3140.620000000', 'game_x': '2472.020019531', 'game_y': '0.199999988', 'game_z': '2922.620117188', 'angle_rad': '-2.849773595', 'sx': '0.847222206', 'sy': '1.115679741', 'sz': '0.895689675', 'threshold_x': '2473.339368286', 'threshold_z': '2918.228069458', 'outward_x': '0.287694852', 'outward_z': '-0.957722127', 'shell_width': '14.097777516', 'shell_depth': '9.171862274', 'ground_storey_height': '4.396893859', 'upper_storey_height': '3.469763994', 'storeys': '2', 'door_width': '1.574138860', 'door_height': '2.977749228', 'door_local_x': '0.000000000', 'door_local_z': '4.585931137', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=268
ROLE_INDEX=31
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
