"""E08251 — Coffrets d’archives du foyer ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E08251', 'entrance_id': '108251', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+01_+11', 'plan_x': '-2455.220000000', 'plan_z': '3088.410000000', 'game_x': '378.779998779', 'game_y': '0.259999990', 'game_z': '2870.409912109', 'angle_rad': '0.304385416', 'sx': '0.710000021', 'sy': '1.025470495', 'sz': '1.043103454', 'threshold_x': '377.179357147', 'threshold_z': '2875.505097351', 'outward_x': '-0.299706899', 'outward_z': '0.954031328', 'shell_width': '11.814400356', 'shell_depth': '10.681379364', 'ground_storey_height': '4.133671566', 'upper_storey_height': '3.189213240', 'storeys': '2', 'door_width': '1.604600048', 'door_height': '2.811840098', 'door_local_x': '0.000000000', 'door_local_z': '5.340689682', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=237
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
