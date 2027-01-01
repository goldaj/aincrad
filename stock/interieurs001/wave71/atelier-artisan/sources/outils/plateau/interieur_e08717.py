"""E08717 — Maison-atelier de broches à deux feuilles en diagonale ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E08717', 'entrance_id': '108717', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+13_+11', 'plan_x': '525.980000000', 'plan_z': '3164.520000000', 'game_x': '3359.979980469', 'game_y': '0.163920000', 'game_z': '2946.520019531', 'angle_rad': '-2.813470746', 'sx': '1.246111113', 'sy': '1.063131452', 'sz': '0.906896545', 'threshold_x': '3361.476360168', 'threshold_z': '2942.124433289', 'outward_x': '0.322265703', 'outward_z': '-0.946649258', 'shell_width': '20.735288926', 'shell_depth': '9.286620617', 'ground_storey_height': '3.972922235', 'upper_storey_height': '3.306338814', 'storeys': '3', 'door_width': '2.816211116', 'door_height': '2.915106440', 'door_local_x': '0.000000000', 'door_local_z': '4.643310309', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=348
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
