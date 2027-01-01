"""E08243 — Atelier des assiettes de biscuits à coins ronds ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E08243', 'entrance_id': '108243', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+01_+11', 'plan_x': '-2541.760000000', 'plan_z': '3086.720000000', 'game_x': '292.239990234', 'game_y': '0.259999990', 'game_z': '2868.719970703', 'angle_rad': '-0.625002403', 'sx': '1.131111138', 'sy': '1.010421515', 'sz': '0.968103478', 'threshold_x': '295.140145569', 'threshold_z': '2872.739656372', 'outward_x': '0.585099221', 'outward_z': '0.810961714', 'shell_width': '18.821689329', 'shell_depth': '9.913379614', 'ground_storey_height': '4.073009125', 'upper_storey_height': '3.142410910', 'storeys': '2', 'door_width': '2.556311171', 'door_height': '2.770575793', 'door_local_x': '0.000000000', 'door_local_z': '4.956689807', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=304
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
