"""E09530 — Atelier des corbeilles de linge plié ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E09530', 'entrance_id': '109530', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+11', 'plan_x': '909.670000000', 'plan_z': '3282.520000000', 'game_x': '3743.669921875', 'game_y': '0.020000000', 'game_z': '3064.520019531', 'angle_rad': '2.570695454', 'sx': '0.998333312', 'sy': '1.108628988', 'sz': '0.887931011', 'threshold_x': '3741.213209991', 'threshold_z': '3060.694766235', 'outward_x': '-0.540387184', 'outward_z': '-0.841416479', 'shell_width': '16.612266310', 'shell_depth': '9.092413553', 'ground_storey_height': '4.142946529', 'upper_storey_height': '3.447836154', 'storeys': '3', 'door_width': '2.256233285', 'door_height': '3.039860686', 'door_local_x': '0.000000000', 'door_local_z': '4.546206777', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=332
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
