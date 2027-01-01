"""E08708 — Maison-atelier de gâteaux à trois quartiers de fruits ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E08708', 'entrance_id': '108708', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+11', 'plan_x': '-884.770000000', 'plan_z': '3163.410000000', 'game_x': '1949.229980469', 'game_y': '0.168359995', 'game_z': '2945.409912109', 'angle_rad': '-2.673320818', 'sx': '1.402777797', 'sy': '1.093640924', 'sz': '1.071551704', 'threshold_x': '1951.706213837', 'threshold_z': '2940.514174500', 'outward_x': '0.451344833', 'outward_z': '-0.892349618', 'shell_width': '23.342222535', 'shell_depth': '10.972689449', 'ground_storey_height': '4.086936131', 'upper_storey_height': '3.401223272', 'storeys': '3', 'door_width': '3.170277820', 'door_height': '2.998763412', 'door_local_x': '0.000000000', 'door_local_z': '5.486344725', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=284
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
