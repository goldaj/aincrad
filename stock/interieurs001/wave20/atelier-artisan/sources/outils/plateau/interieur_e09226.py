"""E09226 — Atelier des médaillons à motifs de pétales creux ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E09226', 'entrance_id': '109226', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+03_+11', 'plan_x': '-2048.480000000', 'plan_z': '3240.130000000', 'game_x': '785.520019531', 'game_y': '0.070000000', 'game_z': '3022.129882812', 'angle_rad': '2.576105982', 'sx': '0.875555574', 'sy': '1.090988636', 'sz': '0.998275861', 'threshold_x': '782.781316528', 'threshold_z': '3017.814377136', 'outward_x': '-0.535826790', 'outward_z': '-0.844327929', 'shell_width': '14.569244751', 'shell_depth': '10.222344815', 'ground_storey_height': '3.917740192', 'upper_storey_height': '3.392974658', 'storeys': '3', 'door_width': '1.978755597', 'door_height': '2.991490840', 'door_local_x': '0.000000000', 'door_local_z': '5.111172408', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=286
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
