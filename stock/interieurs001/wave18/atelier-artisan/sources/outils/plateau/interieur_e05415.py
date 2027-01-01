"""E05415 — Atelier des tourneurs de petits rouleaux à décor ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E05415', 'entrance_id': '105415', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+19_+09', 'plan_x': '2126.490000000', 'plan_z': '2599.810000000', 'game_x': '4960.490234375', 'game_y': '0.870000005', 'game_z': '2381.810058594', 'angle_rad': '-2.905449597', 'sx': '1.160555533', 'sy': '1.089609861', 'sz': '0.992241400', 'threshold_x': '4961.678787613', 'threshold_z': '2376.870772705', 'outward_x': '0.233954472', 'outward_z': '-0.972247553', 'shell_width': '19.311644074', 'shell_depth': '10.160551932', 'ground_storey_height': '4.071872052', 'upper_storey_height': '3.388686669', 'storeys': '3', 'door_width': '2.622855505', 'door_height': '2.987710240', 'door_local_x': '0.000000000', 'door_local_z': '5.080275966', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=91
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
