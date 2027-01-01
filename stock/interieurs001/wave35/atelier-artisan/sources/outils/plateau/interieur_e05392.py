"""E05392 — Maison-atelier de tournage de supports de petits vases à triple gorge ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E05392', 'entrance_id': '105392', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+09', 'plan_x': '1065.700000000', 'plan_z': '2596.200000000', 'game_x': '3899.699951172', 'game_y': '0.870000005', 'game_z': '2378.199951172', 'angle_rad': '-0.161268417', 'sx': '1.234444472', 'sy': '1.069696426', 'sz': '1.024137915', 'threshold_x': '3900.541915359', 'threshold_z': '2383.375498657', 'outward_x': '0.160570294', 'outward_z': '0.987024407', 'shell_width': '20.541156019', 'shell_depth': '10.487172253', 'ground_storey_height': '4.095867617', 'upper_storey_height': '3.326755886', 'storeys': '2', 'door_width': '2.789844507', 'door_height': '2.933107601', 'door_local_x': '0.000000000', 'door_local_z': '5.243586127', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=68
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
