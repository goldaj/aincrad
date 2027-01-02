"""E08945 — Maison-atelier de plateaux à coupe basse et deux bouchées entaillées ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E08945', 'entrance_id': '108945', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+11', 'plan_x': '-1603.950000000', 'plan_z': '3199.820000000', 'game_x': '1230.050048828', 'game_y': '0.119999997', 'game_z': '2981.820068359', 'angle_rad': '0.164410008', 'sx': '0.832222242', 'sy': '1.000913143', 'sz': '1.095689654', 'threshold_x': '1229.131869583', 'threshold_z': '2987.354349976', 'outward_x': '-0.163670324', 'outward_z': '0.986515091', 'shell_width': '13.848178111', 'shell_depth': '11.219862055', 'ground_storey_height': '3.594279097', 'upper_storey_height': '3.112839875', 'storeys': '3', 'door_width': '1.880822267', 'door_height': '2.744503839', 'door_local_x': '0.000000000', 'door_local_z': '5.609931028', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=241
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
