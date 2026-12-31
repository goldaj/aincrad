"""E05820 — Vergers des clochers ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E05820', 'entrance_id': '105820', 'model': 'Rue5', 'bank': 'ville', 'role_hint': 'Fruit', 'roof': 'pots', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+09', 'plan_x': '-315.780000000', 'plan_z': '2665.970000000', 'game_x': '2518.219970703', 'game_y': '0.779999971', 'game_z': '2447.969970703', 'angle_rad': '-2.479938360', 'sx': '1.283888891', 'sy': '1.093809724', 'sz': '1.031034510', 'threshold_x': '2521.463445740', 'threshold_z': '2443.805043335', 'outward_x': '0.614422892', 'outward_z': '-0.788976876', 'shell_width': '21.363911143', 'shell_depth': '10.557793386', 'ground_storey_height': '4.310704122', 'upper_storey_height': '3.401748241', 'storeys': '2', 'door_width': '2.385465559', 'door_height': '2.919378153', 'door_local_x': '0.000000000', 'door_local_z': '5.278896693', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=66
ROLE_INDEX=30
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
