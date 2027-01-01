"""E08333 — Maison-atelier de pochettes à insert en V et grain ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E08333', 'entrance_id': '108333', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+05_+11', 'plan_x': '-1543.270000000', 'plan_z': '3103.550000000', 'game_x': '1290.729980469', 'game_y': '0.247799993', 'game_z': '2885.550048828', 'angle_rad': '0.126885439', 'sx': '1.112777808', 'sy': '0.952560604', 'sz': '1.121551695', 'threshold_x': '1290.003314056', 'threshold_z': '2891.246229858', 'outward_x': '-0.126545239', 'outward_z': '0.991960837', 'shell_width': '18.516622732', 'shell_depth': '11.484689357', 'ground_storey_height': '3.420645128', 'upper_storey_height': '2.962463477', 'storeys': '3', 'door_width': '2.514877847', 'door_height': '2.611921175', 'door_local_x': '0.000000000', 'door_local_z': '5.742344678', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=330
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
