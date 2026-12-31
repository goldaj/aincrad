"""E05259 — Atelier des tiroirs à séparateurs ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E05259', 'entrance_id': '105259', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+09', 'plan_x': '-866.780000000', 'plan_z': '2575.080000000', 'game_x': '1967.219970703', 'game_y': '0.899999976', 'game_z': '2357.080078125', 'angle_rad': '0.464781193', 'sx': '0.819444422', 'sy': '0.996797800', 'sz': '0.911206880', 'threshold_x': '1965.128820801', 'threshold_z': '2361.250552368', 'outward_x': '-0.448227216', 'outward_z': '0.893919662', 'shell_width': '13.635555177', 'shell_depth': '9.330758453', 'ground_storey_height': '3.816738776', 'upper_storey_height': '3.100041158', 'storeys': '2', 'door_width': '1.851944393', 'door_height': '2.733219568', 'door_local_x': '0.000000000', 'door_local_z': '4.665379226', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=32
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
