"""E05515 — Bretzels du matin ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E05515', 'entrance_id': '105515', 'model': 'Rue1', 'bank': 'ville', 'role_hint': 'Pain', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+10_+09', 'plan_x': '-232.990000000', 'plan_z': '2616.000000000', 'game_x': '2601.010009766', 'game_y': '0.847999990', 'game_z': '2398.000000000', 'angle_rad': '0.576482269', 'sx': '1.352777767', 'sy': '1.105636358', 'sz': '1.085344837', 'threshold_x': '2597.981029663', 'threshold_z': '2402.658878174', 'outward_x': '-0.545078102', 'outward_z': '0.838385271', 'shell_width': '22.510222047', 'shell_depth': '11.113931132', 'ground_storey_height': '4.133974344', 'upper_storey_height': '3.438529074', 'storeys': '3', 'door_width': '2.513461092', 'door_height': '2.950943440', 'door_local_x': '0.000000000', 'door_local_z': '5.556965566', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=105
ROLE_INDEX=30
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
