"""E09792 — Maison-atelier de montage des petits supports de linge et verre ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E09792', 'entrance_id': '109792', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+12', 'plan_x': '2020.050000000', 'plan_z': '3321.260000000', 'game_x': '4854.049804688', 'game_y': '-0.023040000', 'game_z': '3103.260009766', 'angle_rad': '-0.517315588', 'sx': '1.055000024', 'sy': '0.958657622', 'sz': '0.990517263', 'threshold_x': '4856.557883148', 'threshold_z': '3107.667858582', 'outward_x': '0.494548766', 'outward_z': '0.869149882', 'shell_width': '17.555200395', 'shell_depth': '10.142896775', 'ground_storey_height': '3.582503535', 'upper_storey_height': '2.981425205', 'storeys': '3', 'door_width': '2.384300054', 'door_height': '2.628639200', 'door_local_x': '0.000000000', 'door_local_z': '5.071448388', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=400
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
