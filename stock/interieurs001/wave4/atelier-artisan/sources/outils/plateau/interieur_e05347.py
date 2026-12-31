"""E05347 — Treillis pour plantes grimpantes ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E05347', 'entrance_id': '105347', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+09', 'plan_x': '-1078.990000000', 'plan_z': '2589.090000000', 'game_x': '1755.010009766', 'game_y': '0.879999995', 'game_z': '2371.090087891', 'angle_rad': '-0.653800334', 'sx': '1.304999959', 'sy': '0.955111742', 'sz': '1.121551726', 'threshold_x': '1758.502546387', 'threshold_z': '2375.648235779', 'outward_x': '0.608207413', 'outward_z': '0.793778145', 'shell_width': '21.715199322', 'shell_depth': '11.484689673', 'ground_storey_height': '3.569252580', 'upper_storey_height': '2.970397518', 'storeys': '3', 'door_width': '2.949299908', 'door_height': '2.618916397', 'door_local_x': '0.000000000', 'door_local_z': '5.742344836', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=34
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
