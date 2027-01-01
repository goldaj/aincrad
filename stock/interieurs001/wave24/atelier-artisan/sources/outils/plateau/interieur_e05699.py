"""E05699 — Maison-atelier de montage des poignées arquées ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E05699', 'entrance_id': '105699', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+09', 'plan_x': '-1941.920000000', 'plan_z': '2646.460000000', 'game_x': '892.080017090', 'game_y': '0.810000002', 'game_z': '2428.459960938', 'angle_rad': '2.954493352', 'sx': '0.766111088', 'sy': '1.077792645', 'sz': '0.881896545', 'threshold_x': '891.240126038', 'threshold_z': '2424.023452148', 'outward_x': '-0.186009606', 'outward_z': '-0.982547926', 'shell_width': '12.748088497', 'shell_depth': '9.030620624', 'ground_storey_height': '4.027711112', 'upper_storey_height': '3.351935124', 'storeys': '3', 'door_width': '1.731411058', 'door_height': '2.955307431', 'door_local_x': '0.000000000', 'door_local_z': '4.515310312', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=117
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
