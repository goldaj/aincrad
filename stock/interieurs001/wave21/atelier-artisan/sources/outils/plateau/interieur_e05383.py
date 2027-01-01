"""E05383 — Maison-atelier de montage de cadres de lecture ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E05383', 'entrance_id': '105383', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+09', 'plan_x': '-1114.660000000', 'plan_z': '2594.810000000', 'game_x': '1719.339965820', 'game_y': '0.872759998', 'game_z': '2376.810058594', 'angle_rad': '-0.703716729', 'sx': '1.165555568', 'sy': '1.012615561', 'sz': '0.964655178', 'threshold_x': '1722.535797424', 'threshold_z': '2380.575788574', 'outward_x': '0.647055942', 'outward_z': '0.762442527', 'shell_width': '19.394844655', 'shell_depth': '9.878069027', 'ground_storey_height': '4.081853328', 'upper_storey_height': '3.149234396', 'storeys': '2', 'door_width': '2.634155584', 'door_height': '2.776591870', 'door_local_x': '0.000000000', 'door_local_z': '4.939034514', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=59
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
