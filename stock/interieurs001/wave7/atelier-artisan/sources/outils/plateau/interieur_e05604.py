"""E05604 — Foulards noués des pèlerins ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E05604', 'entrance_id': '105604', 'model': 'Rue2', 'bank': 'ville', 'role_hint': 'Drap', 'roof': 'pots', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+09', 'plan_x': '-1272.280000000', 'plan_z': '2630.270000000', 'game_x': '1561.719970703', 'game_y': '0.829999983', 'game_z': '2412.270019531', 'angle_rad': '0.409279717', 'sx': '1.102777772', 'sy': '1.027784586', 'sz': '0.868965537', 'threshold_x': '1559.949456024', 'threshold_z': '2416.351661377', 'outward_x': '-0.397948638', 'outward_z': '0.917407696', 'shell_width': '18.350222128', 'shell_depth': '8.898207097', 'ground_storey_height': '3.928192688', 'upper_storey_height': '3.196410062', 'storeys': '2', 'door_width': '2.048961101', 'door_height': '2.743157060', 'door_local_x': '0.000000000', 'door_local_z': '4.449103548', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=108
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
