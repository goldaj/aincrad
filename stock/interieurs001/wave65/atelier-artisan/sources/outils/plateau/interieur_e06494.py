"""E06494 — Maison-atelier de bols à pied bas et quatre bandes fines ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E06494', 'entrance_id': '106494', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+13_+09', 'plan_x': '586.640000000', 'plan_z': '2776.980000000', 'game_x': '3420.639892578', 'game_y': '0.644079983', 'game_z': '2558.979980469', 'angle_rad': '0.704414893', 'sx': '1.368333349', 'sy': '0.937154710', 'sz': '0.980172399', 'threshold_x': '3417.389982910', 'threshold_z': '2562.804017029', 'outward_x': '-0.647588094', 'outward_z': '0.761990591', 'shell_width': '22.769066926', 'shell_depth': '10.036965371', 'ground_storey_height': '3.502147152', 'upper_storey_height': '2.914551149', 'storeys': '3', 'door_width': '3.092433369', 'door_height': '2.569678216', 'door_local_x': '0.000000000', 'door_local_z': '5.018482685', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=180
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
