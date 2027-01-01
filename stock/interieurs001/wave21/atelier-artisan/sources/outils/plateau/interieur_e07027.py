"""E07027 — Maison-atelier de tissage de petites étoffes ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E07027', 'entrance_id': '107027', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+10', 'plan_x': '2040.030000000', 'plan_z': '2866.920000000', 'game_x': '4874.029785156', 'game_y': '0.534319997', 'game_z': '2648.919921875', 'angle_rad': '-2.933025799', 'sx': '0.834999991', 'sy': '1.073571444', 'sz': '1.190517294', 'threshold_x': '4875.291896591', 'threshold_z': '2642.956569824', 'outward_x': '0.207058026', 'outward_z': '-0.978328664', 'shell_width': '13.894399856', 'shell_depth': '12.190897089', 'ground_storey_height': '4.011936485', 'upper_storey_height': '3.338807189', 'storeys': '3', 'door_width': '1.887099980', 'door_height': '2.943732898', 'door_local_x': '0.000000000', 'door_local_z': '6.095448544', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=153
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
