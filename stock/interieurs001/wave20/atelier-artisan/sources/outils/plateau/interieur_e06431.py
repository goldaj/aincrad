"""E06431 — Atelier des coupelles à liseré ondulé ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E06431', 'entrance_id': '106431', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+20_+09', 'plan_x': '2399.160000000', 'plan_z': '2766.280000000', 'game_x': '5233.160156250', 'game_y': '0.659999967', 'game_z': '2548.280029297', 'angle_rad': '-2.867401425', 'sx': '0.948888888', 'sy': '0.983847141', 'sz': '1.204310350', 'threshold_x': '5234.829733276', 'threshold_z': '2542.344296875', 'outward_x': '0.270768466', 'outward_z': '-0.962644502', 'shell_width': '15.789511097', 'shell_depth': '12.332137987', 'ground_storey_height': '3.676636767', 'upper_storey_height': '3.059764609', 'storeys': '3', 'door_width': '2.144488887', 'door_height': '2.697708861', 'door_local_x': '0.000000000', 'door_local_z': '6.166068993', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=117
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
