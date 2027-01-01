"""E05838 — Maison-atelier de pots à deux bandes à l’épaule ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E05838', 'entrance_id': '105838', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+16_+09', 'plan_x': '1336.870000000', 'plan_z': '2668.720000000', 'game_x': '4170.870117188', 'game_y': '0.779999971', 'game_z': '2450.719970703', 'angle_rad': '-0.131597820', 'sx': '0.887222245', 'sy': '0.941430688', 'sz': '1.113793109', 'threshold_x': '4171.618405457', 'threshold_z': '2456.373283691', 'outward_x': '0.131218314', 'outward_z': '0.991353496', 'shell_width': '14.763378155', 'shell_depth': '11.405241440', 'ground_storey_height': '3.380677600', 'upper_storey_height': '2.927849439', 'storeys': '3', 'door_width': '2.005122273', 'door_height': '2.581402946', 'door_local_x': '0.000000000', 'door_local_z': '5.702620720', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=84
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
