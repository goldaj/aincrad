"""E05636 — Atelier des supports de chaudrons ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E05636', 'entrance_id': '105636', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+09', 'plan_x': '1060.740000000', 'plan_z': '2635.030000000', 'game_x': '3894.739990234', 'game_y': '0.821879983', 'game_z': '2417.030029297', 'angle_rad': '2.994286862', 'sx': '0.820000010', 'sy': '0.986987293', 'sz': '0.996551747', 'threshold_x': '3893.991100540', 'threshold_z': '2411.982942200', 'outward_x': '-0.146773638', 'outward_z': '-0.989170106', 'shell_width': '13.644800162', 'shell_depth': '10.204689891', 'ground_storey_height': '3.779174344', 'upper_storey_height': '3.069530481', 'storeys': '2', 'door_width': '1.853200022', 'door_height': '2.706319157', 'door_local_x': '0.000000000', 'door_local_z': '5.102344945', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=43
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
