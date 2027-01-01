"""E09922 — Maison-atelier de montage des boîtes de brosses jumelles ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E09922', 'entrance_id': '109922', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+12', 'plan_x': '2307.880000000', 'plan_z': '3342.520000000', 'game_x': '5141.879882812', 'game_y': '-0.049999997', 'game_z': '3124.520019531', 'angle_rad': '2.712241645', 'sx': '0.776666652', 'sy': '1.029259562', 'sz': '0.831896565', 'threshold_x': '5140.106813660', 'threshold_z': '3120.647300720', 'outward_x': '-0.416280804', 'outward_z': '-0.909236104', 'shell_width': '12.923733086', 'shell_depth': '8.518620830', 'ground_storey_height': '4.148945296', 'upper_storey_height': '3.200997239', 'storeys': '2', 'door_width': '1.755266633', 'door_height': '2.822229720', 'door_local_x': '0.000000000', 'door_local_z': '4.259310415', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=325
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
