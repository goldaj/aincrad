"""E05646 — Rouages du clocher ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E05646', 'entrance_id': '105646', 'model': 'Rue0', 'bank': 'ville', 'role_hint': 'Cadran', 'roof': 'ardoise', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+09', 'plan_x': '818.100000000', 'plan_z': '2637.370000000', 'game_x': '3652.100097656', 'game_y': '0.819999993', 'game_z': '2419.370117188', 'angle_rad': '-0.529707440', 'sx': '0.709444417', 'sy': '1.045127869', 'sz': '1.077586208', 'threshold_x': '3654.887854309', 'threshold_z': '2424.131247864', 'outward_x': '0.505280897', 'outward_z': '0.862954932', 'shell_width': '11.805155098', 'shell_depth': '11.034482765', 'ground_storey_height': '4.159608917', 'upper_storey_height': '3.250347672', 'storeys': '2', 'door_width': '1.318147727', 'door_height': '2.789446281', 'door_local_x': '0.000000000', 'door_local_z': '5.517241382', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=64
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
