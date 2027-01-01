"""E07810 — Maison-atelier de petits treillis à nervures en deux arcs jumelés ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E07810', 'entrance_id': '107810', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+10', 'plan_x': '-1706.530000000', 'plan_z': '3006.100000000', 'game_x': '1127.469970703', 'game_y': '0.359999985', 'game_z': '2788.100097656', 'angle_rad': '-2.486745119', 'sx': '1.176111099', 'sy': '1.018905401', 'sz': '0.873275846', 'threshold_x': '1130.193085937', 'threshold_z': '2784.553828430', 'outward_x': '0.609038324', 'outward_z': '-0.793140794', 'shell_width': '19.570488680', 'shell_depth': '8.942344660', 'ground_storey_height': '3.807649484', 'upper_storey_height': '3.168795798', 'storeys': '3', 'door_width': '2.658011083', 'door_height': '2.793838610', 'door_local_x': '0.000000000', 'door_local_z': '4.471172330', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=237
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
