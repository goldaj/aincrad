"""E09253 — Maison-atelier de boîtes à laine à deux séparations ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E09253', 'entrance_id': '109253', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+11', 'plan_x': '-2281.820000000', 'plan_z': '3244.300000000', 'game_x': '552.179992676', 'game_y': '0.064800002', 'game_z': '3026.300048828', 'angle_rad': '0.389557507', 'sx': '0.733888888', 'sy': '0.974036276', 'sz': '1.057758646', 'threshold_x': '550.123213806', 'threshold_z': '3031.310011902', 'outward_x': '-0.379779112', 'outward_z': '0.925077200', 'shell_width': '12.211911097', 'shell_depth': '10.831448531', 'ground_storey_height': '3.497764268', 'upper_storey_height': '3.029252819', 'storeys': '3', 'door_width': '1.658588887', 'door_height': '2.670807470', 'door_local_x': '0.000000000', 'door_local_z': '5.415724265', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=324
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
