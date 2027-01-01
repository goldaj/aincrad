"""E09230 — Maison-atelier de figurines de tortues à carapace nervurée ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E09230', 'entrance_id': '109230', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+11', 'plan_x': '-350.160000000', 'plan_z': '3240.820000000', 'game_x': '2483.840087891', 'game_y': '0.070000000', 'game_z': '3022.820068359', 'angle_rad': '0.348018635', 'sx': '0.722777803', 'sy': '1.035042167', 'sz': '1.008620689', 'threshold_x': '2482.078931427', 'threshold_z': '3027.674617615', 'outward_x': '-0.341035896', 'outward_z': '0.940050274', 'shell_width': '12.027022647', 'shell_depth': '10.328275860', 'ground_storey_height': '3.867952577', 'upper_storey_height': '3.218981138', 'storeys': '3', 'door_width': '1.633477835', 'door_height': '2.838085621', 'door_local_x': '0.000000000', 'door_local_z': '5.164137930', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=268
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
