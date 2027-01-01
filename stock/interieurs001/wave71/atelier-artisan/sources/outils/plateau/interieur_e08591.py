"""E08591 — Maison-atelier de figurines de petits canards ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E08591', 'entrance_id': '108591', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+11', 'plan_x': '1980.040000000', 'plan_z': '3144.800000000', 'game_x': '4814.040039062', 'game_y': '0.192800000', 'game_z': '2926.800048828', 'angle_rad': '-2.738247056', 'sx': '0.967777771', 'sy': '1.029326320', 'sz': '0.967241371', 'threshold_x': '4815.983795624', 'threshold_z': '2922.245178223', 'outward_x': '0.392497656', 'outward_z': '-0.919753005', 'shell_width': '16.103822108', 'shell_depth': '9.904551641', 'ground_storey_height': '3.846592457', 'upper_storey_height': '3.201204854', 'storeys': '3', 'door_width': '2.187177762', 'door_height': '2.822412769', 'door_local_x': '0.000000000', 'door_local_z': '4.952275820', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=308
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
