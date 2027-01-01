"""E05969 — Atelier des artisans de tasses à oreille double ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E05969', 'entrance_id': '105969', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+09', 'plan_x': '1896.060000000', 'plan_z': '2690.580000000', 'game_x': '4730.060058594', 'game_y': '0.759679973', 'game_z': '2472.580078125', 'angle_rad': '0.225496527', 'sx': '1.225555596', 'sy': '1.018670678', 'sz': '0.840517268', 'threshold_x': '4729.097849045', 'threshold_z': '2476.774577026', 'outward_x': '-0.223590347', 'outward_z': '0.974683209', 'shell_width': '20.393245117', 'shell_depth': '8.606896827', 'ground_storey_height': '4.106261504', 'upper_storey_height': '3.168065809', 'storeys': '2', 'door_width': '2.769755647', 'door_height': '2.793194999', 'door_local_x': '0.000000000', 'door_local_z': '4.303448414', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=85
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
