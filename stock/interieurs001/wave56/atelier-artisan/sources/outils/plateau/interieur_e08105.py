"""E08105 — Maison-atelier de tartes à trois nœuds de pâte ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E08105', 'entrance_id': '108105', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+11', 'plan_x': '-2064.330000000', 'plan_z': '3062.200000000', 'game_x': '769.669982910', 'game_y': '0.299999982', 'game_z': '2844.199951172', 'angle_rad': '-3.102846345', 'sx': '0.754999995', 'sy': '1.025509715', 'sz': '0.839655159', 'threshold_x': '769.836512947', 'threshold_z': '2839.904143372', 'outward_x': '0.038736615', 'outward_z': '-0.999249456', 'shell_width': '12.563199914', 'shell_depth': '8.598068832', 'ground_storey_height': '3.926676699', 'upper_storey_height': '3.189335214', 'storeys': '2', 'door_width': '1.706299988', 'door_height': '2.811947639', 'door_local_x': '0.000000000', 'door_local_z': '4.299034416', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=263
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
