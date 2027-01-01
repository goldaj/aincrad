"""E07156 — Maison-atelier de jardinières à casiers en trois colonnes ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E07156', 'entrance_id': '107156', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+10', 'plan_x': '-750.100000000', 'plan_z': '2891.020000000', 'game_x': '2083.899902344', 'game_y': '0.509999990', 'game_z': '2673.020019531', 'angle_rad': '0.431270860', 'sx': '1.429999989', 'sy': '1.065462589', 'sz': '0.909482778', 'threshold_x': '2081.953344421', 'threshold_z': '2677.250195313', 'outward_x': '-0.418025633', 'outward_z': '0.908435231', 'shell_width': '23.795199822', 'shell_depth': '9.313103647', 'ground_storey_height': '3.981633696', 'upper_storey_height': '3.313588653', 'storeys': '3', 'door_width': '3.231799976', 'door_height': '2.921498420', 'door_local_x': '0.000000000', 'door_local_z': '4.656551824', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=240
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
