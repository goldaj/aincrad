"""E05691 — Atelier des manches de pinceaux domestiques ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E05691', 'entrance_id': '105691', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+17_+09', 'plan_x': '1719.760000000', 'plan_z': '2645.200000000', 'game_x': '4553.759765625', 'game_y': '0.811200023', 'game_z': '2427.199951172', 'angle_rad': '0.207868721', 'sx': '1.152777744', 'sy': '0.971327245', 'sz': '0.941379297', 'threshold_x': '4552.765066757', 'threshold_z': '2431.916055908', 'outward_x': '-0.206374971', 'outward_z': '0.978472979', 'shell_width': '19.182221667', 'shell_depth': '9.639724005', 'ground_storey_height': '3.915420126', 'upper_storey_height': '3.020827733', 'storeys': '2', 'door_width': '2.605277702', 'door_height': '2.663379306', 'door_local_x': '0.000000000', 'door_local_z': '4.819862002', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=87
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
