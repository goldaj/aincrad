"""E09148 — Bouquets séchés des logis ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E09148', 'entrance_id': '109148', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+11', 'plan_x': '711.040000000', 'plan_z': '3228.820000000', 'game_x': '3545.040039062', 'game_y': '0.089999996', 'game_z': '3010.820068359', 'angle_rad': '-0.116064397', 'sx': '0.742222240', 'sy': '1.088066339', 'sz': '0.981034453', 'threshold_x': '3545.621710510', 'threshold_z': '3015.809171143', 'outward_x': '0.115803990', 'outward_z': '0.993272086', 'shell_width': '12.350578069', 'shell_depth': '10.045792802', 'ground_storey_height': '4.066103911', 'upper_storey_height': '3.383886316', 'storeys': '3', 'door_width': '1.677422262', 'door_height': '2.983477903', 'door_local_x': '0.000000000', 'door_local_z': '5.022896401', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=338
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
