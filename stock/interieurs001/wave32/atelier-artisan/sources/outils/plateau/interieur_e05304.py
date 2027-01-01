"""E05304 — Maison-atelier de tournage de porte-flacons à pied moulé ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E05304', 'entrance_id': '105304', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+09', 'plan_x': '807.600000000', 'plan_z': '2581.710000000', 'game_x': '3641.600097656', 'game_y': '0.889999986', 'game_z': '2363.709960938', 'angle_rad': '-0.538434076', 'sx': '1.414999954', 'sy': '1.080533385', 'sz': '1.106896563', 'threshold_x': '3644.506250610', 'threshold_z': '2368.575419006', 'outward_x': '0.512792255', 'outward_z': '0.858512727', 'shell_width': '23.545599242', 'shell_depth': '11.334620807', 'ground_storey_height': '3.880195387', 'upper_storey_height': '3.360458828', 'storeys': '3', 'door_width': '3.197899897', 'door_height': '2.962822542', 'door_local_x': '0.000000000', 'door_local_z': '5.667310404', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=77
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
