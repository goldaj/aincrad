"""E08550 — Graineterie des moissons ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E08550', 'entrance_id': '108550', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+20_+11', 'plan_x': '2403.760000000', 'plan_z': '3138.360000000', 'game_x': '5237.759765625', 'game_y': '0.199999988', 'game_z': '2920.360107422', 'angle_rad': '0.608247236', 'sx': '0.732222230', 'sy': '1.029163361', 'sz': '1.068103429', 'threshold_x': '5234.634792786', 'threshold_z': '2924.847992249', 'outward_x': '-0.571429932', 'outward_z': '0.820650860', 'shell_width': '12.184177904', 'shell_depth': '10.937379113', 'ground_storey_height': '4.148557507', 'upper_storey_height': '3.200698051', 'storeys': '2', 'door_width': '1.654822239', 'door_height': '2.821965935', 'door_local_x': '0.000000000', 'door_local_z': '5.468689556', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=245
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
