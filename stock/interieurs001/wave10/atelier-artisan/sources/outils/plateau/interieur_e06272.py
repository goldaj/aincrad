"""E06272 — Atelier des bols en forme de pétales ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E06272', 'entrance_id': '106272', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+17_+09', 'plan_x': '1636.210000000', 'plan_z': '2740.080000000', 'game_x': '4470.209960938', 'game_y': '0.689999998', 'game_z': '2522.080078125', 'angle_rad': '0.260054067', 'sx': '0.966111097', 'sy': '1.019339681', 'sz': '1.068103437', 'threshold_x': '4468.803781433', 'threshold_z': '2527.364888916', 'outward_x': '-0.257132801', 'outward_z': '0.966376077', 'shell_width': '16.076088650', 'shell_depth': '10.937379192', 'ground_storey_height': '4.108958253', 'upper_storey_height': '3.170146407', 'storeys': '2', 'door_width': '2.183411079', 'door_height': '2.795029404', 'door_local_x': '0.000000000', 'door_local_z': '5.468689596', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=152
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
