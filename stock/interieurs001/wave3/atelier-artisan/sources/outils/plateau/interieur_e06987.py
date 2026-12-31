"""E06987 — Tabliers brodés des foyers ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E06987', 'entrance_id': '106987', 'model': 'Rue2', 'bank': 'ville', 'role_hint': 'Drap', 'roof': 'pots', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+12_+10', 'plan_x': '306.720000000', 'plan_z': '2859.930000000', 'game_x': '3140.719970703', 'game_y': '0.550000012', 'game_z': '2641.929931641', 'angle_rad': '2.692519443', 'sx': '1.056666649', 'sy': '1.014544845', 'sz': '1.105172407', 'threshold_x': '3138.263448944', 'threshold_z': '2636.832488403', 'outward_x': '-0.434130823', 'outward_z': '-0.900849837', 'shell_width': '17.582933046', 'shell_depth': '11.316965443', 'ground_storey_height': '3.877590396', 'upper_storey_height': '3.155234467', 'storeys': '2', 'door_width': '1.963286635', 'door_height': '2.707820190', 'door_local_x': '0.000000000', 'door_local_z': '5.658482722', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=157
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
