"""E09612 — Boîtes à bijoux du passage ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E09612', 'entrance_id': '109612', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+14_+12', 'plan_x': '763.730000000', 'plan_z': '3294.890000000', 'game_x': '3597.729980469', 'game_y': '0.002440000', 'game_z': '3076.889892578', 'angle_rad': '-2.860071064', 'sx': '1.355000036', 'sy': '0.960936964', 'sz': '0.995689635', 'threshold_x': '3599.146275787', 'threshold_z': '3071.992647705', 'outward_x': '0.277817660', 'outward_z': '-0.960633826', 'shell_width': '22.547200596', 'shell_depth': '10.195861862', 'ground_storey_height': '3.591021433', 'upper_storey_height': '2.988513957', 'storeys': '3', 'door_width': '3.062300081', 'door_height': '2.634889154', 'door_local_x': '0.000000000', 'door_local_z': '5.097930931', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=295
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
