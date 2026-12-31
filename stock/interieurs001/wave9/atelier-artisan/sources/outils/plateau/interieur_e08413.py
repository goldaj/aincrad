"""E08413 — Atelier des petits bols à épices douces ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E08413', 'entrance_id': '108413', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+01_+11', 'plan_x': '-2358.660000000', 'plan_z': '3116.270000000', 'game_x': '475.339996338', 'game_y': '0.226919994', 'game_z': '2898.270019531', 'angle_rad': '0.392873623', 'sx': '0.738888886', 'sy': '1.041779399', 'sz': '1.068965539', 'threshold_x': '473.244647827', 'threshold_z': '2903.326142273', 'outward_x': '-0.382844682', 'outward_z': '0.923812724', 'shell_width': '12.295111066', 'shell_depth': '10.946207117', 'ground_storey_height': '3.988973318', 'upper_storey_height': '3.239933931', 'storeys': '2', 'door_width': '1.669888883', 'door_height': '2.856559112', 'door_local_x': '0.000000000', 'door_local_z': '5.473103558', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=269
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
