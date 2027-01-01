"""E05538 — Maison-atelier de plaques à relief en quatre arcs ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E05538', 'entrance_id': '105538', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+17_+09', 'plan_x': '1539.940000000', 'plan_z': '2619.340000000', 'game_x': '4373.939941406', 'game_y': '0.839999974', 'game_z': '2401.340087891', 'angle_rad': '-2.903355208', 'sx': '0.695555544', 'sy': '0.994991004', 'sz': '1.198275883', 'threshold_x': '4375.387782135', 'threshold_z': '2395.378200684', 'outward_x': '0.235990222', 'outward_z': '-0.971755430', 'shell_width': '11.574044257', 'shell_depth': '12.270345039', 'ground_storey_height': '3.573012697', 'upper_storey_height': '3.094422024', 'storeys': '3', 'door_width': '1.571955530', 'door_height': '2.728265334', 'door_local_x': '0.000000000', 'door_local_z': '6.135172520', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=53
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
