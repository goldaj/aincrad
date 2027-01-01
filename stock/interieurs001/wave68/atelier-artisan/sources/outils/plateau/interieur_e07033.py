"""E07033 — Maison-atelier de cahiers à couverture crantée et carré central ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E07033', 'entrance_id': '107033', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+10', 'plan_x': '-2224.430000000', 'plan_z': '2867.930000000', 'game_x': '609.570007324', 'game_y': '0.530279994', 'game_z': '2649.929931641', 'angle_rad': '3.114540049', 'sx': '1.284444387', 'sy': '1.110246301', 'sz': '1.121551690', 'threshold_x': '609.414680891', 'threshold_z': '2644.189688110', 'outward_x': '-0.027049305', 'outward_z': '-0.999634101', 'shell_width': '21.373154592', 'shell_depth': '11.484689301', 'ground_storey_height': '3.986894466', 'upper_storey_height': '3.452865995', 'storeys': '3', 'door_width': '2.902844314', 'door_height': '3.044295357', 'door_local_x': '0.000000000', 'door_local_z': '5.742344651', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=181
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
