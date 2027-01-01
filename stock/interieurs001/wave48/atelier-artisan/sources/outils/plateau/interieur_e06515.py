"""E06515 — Maison-atelier de glaçage de vases à panse triangulée ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E06515', 'entrance_id': '106515', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+10', 'plan_x': '-732.440000000', 'plan_z': '2779.880000000', 'game_x': '2101.560058594', 'game_y': '0.639999986', 'game_z': '2561.879882812', 'angle_rad': '0.390779221', 'sx': '1.153888901', 'sy': '1.092202306', 'sz': '0.962931056', 'threshold_x': '2099.682098389', 'threshold_z': '2566.438414001', 'outward_x': '-0.380909008', 'outward_z': '0.924612528', 'shell_width': '19.200711314', 'shell_depth': '9.860414014', 'ground_storey_height': '4.182042629', 'upper_storey_height': '3.396749171', 'storeys': '2', 'door_width': '2.607788916', 'door_height': '2.994818722', 'door_local_x': '0.000000000', 'door_local_z': '4.930207007', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=82
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
