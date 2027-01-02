"""E05161 — Maison-atelier de coffrets à deux rouleaux et traverse creusée ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E05161', 'entrance_id': '105161', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+09', 'plan_x': '495.090000000', 'plan_z': '2559.180000000', 'game_x': '3329.090087891', 'game_y': '0.919999957', 'game_z': '2341.179931641', 'angle_rad': '-2.504372962', 'sx': '0.833333332', 'sy': '0.963284373', 'sz': '1.251724118', 'threshold_x': '3332.903103638', 'threshold_z': '2336.028817139', 'outward_x': '0.594963062', 'outward_z': '-0.803753043', 'shell_width': '13.866666651', 'shell_depth': '12.817654965', 'ground_storey_height': '3.459154184', 'upper_storey_height': '2.995814401', 'storeys': '3', 'door_width': '1.883333331', 'door_height': '2.641325752', 'door_local_x': '0.000000000', 'door_local_z': '6.408827482', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=31
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
