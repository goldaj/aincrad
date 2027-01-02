"""E08619 — Maison-atelier de boîtes à laine et petit étui à deux bandes ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E08619', 'entrance_id': '108619', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+11', 'plan_x': '2470.580000000', 'plan_z': '3149.550000000', 'game_x': '5304.580078125', 'game_y': '0.189999998', 'game_z': '2931.550048828', 'angle_rad': '-2.504023864', 'sx': '0.766666647', 'sy': '1.161396146', 'sz': '0.844827593', 'threshold_x': '5307.154814453', 'threshold_z': '2928.074299622', 'outward_x': '0.595243615', 'outward_z': '-0.803545294', 'shell_width': '12.757333001', 'shell_depth': '8.651034552', 'ground_storey_height': '4.170573560', 'upper_storey_height': '3.611942014', 'storeys': '3', 'door_width': '1.732666621', 'door_height': '3.184548232', 'door_local_x': '0.000000000', 'door_local_z': '4.325517276', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=369
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
