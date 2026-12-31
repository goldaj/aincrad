"""E07957 — Tourtes des journées ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E07957', 'entrance_id': '107957', 'model': 'Rue1', 'bank': 'ville', 'role_hint': 'Pain', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+17_+10', 'plan_x': '1709.590000000', 'plan_z': '3033.870000000', 'game_x': '4543.589843750', 'game_y': '0.326519996', 'game_z': '2815.870117188', 'angle_rad': '0.433714309', 'sx': '1.152222256', 'sy': '1.018798113', 'sz': '1.237931033', 'threshold_x': '4540.926249695', 'threshold_z': '2821.621476440', 'outward_x': '-0.420244099', 'outward_z': '0.907411096', 'shell_width': '19.172978336', 'shell_depth': '12.676413775', 'ground_storey_height': '3.809286144', 'upper_storey_height': '3.168462131', 'storeys': '3', 'door_width': '2.140828951', 'door_height': '2.719172163', 'door_local_x': '0.000000000', 'door_local_z': '6.338206887', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=179
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
