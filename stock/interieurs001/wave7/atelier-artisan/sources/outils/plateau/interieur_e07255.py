"""E07255 — Linge de bain des voyageurs ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E07255', 'entrance_id': '107255', 'model': 'Rue2', 'bank': 'ville', 'role_hint': 'Drap', 'roof': 'pots', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+10', 'plan_x': '-309.270000000', 'plan_z': '2908.710000000', 'game_x': '2524.729980469', 'game_y': '0.479999989', 'game_z': '2690.709960938', 'angle_rad': '-2.797588247', 'sx': '0.718888871', 'sy': '1.010677457', 'sz': '0.981034487', 'threshold_x': '2526.424000397', 'threshold_z': '2685.981347351', 'outward_x': '0.337259581', 'outward_z': '-0.941411693', 'shell_width': '11.962310817', 'shell_depth': '10.045793143', 'ground_storey_height': '3.862809240', 'upper_storey_height': '3.143206891', 'storeys': '2', 'door_width': '1.335695523', 'door_height': '2.697498132', 'door_local_x': '0.000000000', 'door_local_z': '5.022896571', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=209
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
