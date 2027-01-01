"""E06624 — Maison-atelier de tasses à anse haute et trois nervures ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E06624', 'entrance_id': '106624', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+10', 'plan_x': '2008.870000000', 'plan_z': '2797.740000000', 'game_x': '4842.870117188', 'game_y': '0.620000005', 'game_z': '2579.739990234', 'angle_rad': '-2.885901918', 'sx': '0.790555542', 'sy': '1.038759828', 'sz': '1.025862054', 'threshold_x': '4844.198524780', 'threshold_z': '2574.658338623', 'outward_x': '0.252913748', 'outward_z': '-0.967488830', 'shell_width': '13.154844219', 'shell_depth': '10.504827430', 'ground_storey_height': '3.881845476', 'upper_storey_height': '3.230543064', 'storeys': '3', 'door_width': '1.786655525', 'door_height': '2.848279447', 'door_local_x': '0.000000000', 'door_local_z': '5.252413715', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=105
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
