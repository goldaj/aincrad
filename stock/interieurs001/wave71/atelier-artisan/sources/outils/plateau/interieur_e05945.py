"""E05945 — Maison-atelier de supports pour lampes à bras en Y ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E05945', 'entrance_id': '105945', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+15_+09', 'plan_x': '1231.460000000', 'plan_z': '2686.270000000', 'game_x': '4065.459960938', 'game_y': '0.759999990', 'game_z': '2468.270019531', 'angle_rad': '3.007725902', 'sx': '0.698888878', 'sy': '0.994008064', 'sz': '0.895689659', 'threshold_x': '4064.847889137', 'threshold_z': '2463.725117798', 'outward_x': '-0.133467288', 'outward_z': '-0.991053219', 'shell_width': '11.629510935', 'shell_depth': '9.171862113', 'ground_storey_height': '3.714608136', 'upper_storey_height': '3.091365080', 'storeys': '3', 'door_width': '1.579488865', 'door_height': '2.725570112', 'door_local_x': '0.000000000', 'door_local_z': '4.585931056', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=61
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
