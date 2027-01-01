"""E05643 — Maison-atelier de supports pour lampes à double anneau ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E05643', 'entrance_id': '105643', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+09', 'plan_x': '1040.890000000', 'plan_z': '2637.080000000', 'game_x': '3874.889892578', 'game_y': '0.819999993', 'game_z': '2419.080078125', 'angle_rad': '-0.088662724', 'sx': '0.956111135', 'sy': '0.994746566', 'sz': '0.980172436', 'threshold_x': '3875.334262199', 'threshold_z': '2424.078848572', 'outward_x': '0.088546606', 'outward_z': '0.996072035', 'shell_width': '15.909689284', 'shell_depth': '10.036965745', 'ground_storey_height': '3.717367916', 'upper_storey_height': '3.093661820', 'storeys': '3', 'door_width': '2.160811165', 'door_height': '2.727595083', 'door_local_x': '0.000000000', 'door_local_z': '5.018482872', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=50
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
