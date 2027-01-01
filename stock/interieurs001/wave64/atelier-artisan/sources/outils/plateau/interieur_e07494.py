"""E07494 — Maison-atelier de jardinières à casiers en deux bandes ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E07494', 'entrance_id': '107494', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+10', 'plan_x': '1917.910000000', 'plan_z': '2946.870000000', 'game_x': '4751.910156250', 'game_y': '0.434519976', 'game_z': '2728.870117188', 'angle_rad': '-2.934596613', 'sx': '0.960555566', 'sy': '1.038070679', 'sz': '1.157758663', 'threshold_x': '4753.128428116', 'threshold_z': '2723.068933716', 'outward_x': '0.205520998', 'outward_z': '-0.978652706', 'shell_width': '15.983644615', 'shell_depth': '11.855448707', 'ground_storey_height': '3.879270126', 'upper_storey_height': '3.228399811', 'storeys': '3', 'door_width': '2.170855579', 'door_height': '2.846389801', 'door_local_x': '0.000000000', 'door_local_z': '5.927724354', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=190
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
