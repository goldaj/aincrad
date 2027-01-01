"""E08486 — Atelier des tartelettes garnies de trois baies ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E08486', 'entrance_id': '108486', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+20_+11', 'plan_x': '2505.260000000', 'plan_z': '3128.580000000', 'game_x': '5339.259765625', 'game_y': '0.209999993', 'game_z': '2910.580078125', 'angle_rad': '-2.529505669', 'sx': '0.751666647', 'sy': '1.035502911', 'sz': '1.108620722', 'threshold_x': '5342.521142883', 'threshold_z': '2905.934439087', 'outward_x': '0.574576804', 'outward_z': '-0.818450668', 'shell_width': '12.507733000', 'shell_depth': '11.352276193', 'ground_storey_height': '3.964940645', 'upper_storey_height': '3.220414052', 'storeys': '2', 'door_width': '1.698766621', 'door_height': '2.839348981', 'door_local_x': '0.000000000', 'door_local_z': '5.676138097', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=256
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
