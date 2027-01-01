"""E08377 — Maison-atelier de petits entremets à deux couches et baies ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E08377', 'entrance_id': '108377', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+11', 'plan_x': '-1056.060000000', 'plan_z': '3110.350000000', 'game_x': '1777.939941406', 'game_y': '0.239999995', 'game_z': '2892.350097656', 'angle_rad': '-0.067893308', 'sx': '0.852777776', 'sy': '0.981144071', 'sz': '1.243103444', 'threshold_x': '1778.371729355', 'threshold_z': '2898.700123901', 'outward_x': '0.067841161', 'outward_z': '0.997696135', 'shell_width': '14.190222194', 'shell_depth': '12.729379269', 'ground_storey_height': '3.666535392', 'upper_storey_height': '3.051358060', 'storeys': '3', 'door_width': '1.927277774', 'door_height': '2.690297042', 'door_local_x': '0.000000000', 'door_local_z': '6.364689635', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=244
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
