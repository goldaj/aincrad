"""E05364 — Atelier des coquetiers à pied tourné ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E05364', 'entrance_id': '105364', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+09', 'plan_x': '-1243.160000000', 'plan_z': '2591.670000000', 'game_x': '1590.839965820', 'game_y': '0.879999995', 'game_z': '2373.669921875', 'angle_rad': '0.102450830', 'sx': '0.698333340', 'sy': '1.025658607', 'sz': '1.069827563', 'threshold_x': '1590.279770851', 'threshold_z': '2379.118717651', 'outward_x': '-0.102271701', 'outward_z': '0.994756502', 'shell_width': '11.620266777', 'shell_depth': '10.955034243', 'ground_storey_height': '3.832886216', 'upper_storey_height': '3.189798269', 'storeys': '3', 'door_width': '1.578233348', 'door_height': '2.812355902', 'door_local_x': '0.000000000', 'door_local_z': '5.477517121', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=62
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
