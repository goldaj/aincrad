"""E08143 — Atelier des petits piquets de plantes ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E08143', 'entrance_id': '108143', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+11', 'plan_x': '579.690000000', 'plan_z': '3068.630000000', 'game_x': '3413.689941406', 'game_y': '0.289999992', 'game_z': '2850.629882812', 'angle_rad': '-0.200538330', 'sx': '1.108333368', 'sy': '1.089174151', 'sz': '0.959482739', 'threshold_x': '3414.668506470', 'threshold_z': '2855.443984375', 'outward_x': '0.199196902', 'outward_z': '0.979959486', 'shell_width': '18.442667241', 'shell_depth': '9.825103244', 'ground_storey_height': '3.911224378', 'upper_storey_height': '3.387331611', 'storeys': '3', 'door_width': '2.504833411', 'door_height': '2.986515523', 'door_local_x': '0.000000000', 'door_local_z': '4.912551622', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=268
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
