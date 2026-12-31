"""E07104 — Atelier des relieurs de livrets à passant ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E07104', 'entrance_id': '107104', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+10', 'plan_x': '1909.090000000', 'plan_z': '2881.110000000', 'game_x': '4743.089843750', 'game_y': '0.519999981', 'game_z': '2663.110107422', 'angle_rad': '-2.832843917', 'sx': '1.128888870', 'sy': '1.026219606', 'sz': '0.924999995', 'threshold_x': '4744.528956909', 'threshold_z': '2658.598051453', 'outward_x': '0.303866778', 'outward_z': '-0.952714533', 'shell_width': '18.784710804', 'shell_depth': '9.471999948', 'ground_storey_height': '3.929394873', 'upper_storey_height': '3.191542976', 'storeys': '2', 'door_width': '2.551288847', 'door_height': '2.813894161', 'door_local_x': '0.000000000', 'door_local_z': '4.735999974', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=155
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
