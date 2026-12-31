"""E08620 — Affinage des vallons ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E08620', 'entrance_id': '108620', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+11', 'plan_x': '-912.650000000', 'plan_z': '3149.590000000', 'game_x': '1921.349975586', 'game_y': '0.189999998', 'game_z': '2931.590087891', 'angle_rad': '-2.630211151', 'sx': '1.042222211', 'sy': '1.122818351', 'sz': '0.987068963', 'threshold_x': '1923.823213196', 'threshold_z': '2927.182830200', 'outward_x': '0.489382480', 'outward_z': '-0.872069257', 'shell_width': '17.342577597', 'shell_depth': '10.107586186', 'ground_storey_height': '4.526080772', 'upper_storey_height': '3.491965071', 'storeys': '2', 'door_width': '2.355422198', 'door_height': '3.078767918', 'door_local_x': '0.000000000', 'door_local_z': '5.053793093', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=337
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
