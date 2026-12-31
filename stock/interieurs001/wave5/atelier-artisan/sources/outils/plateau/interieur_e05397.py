"""E05397 — Malles à kits de couture ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E05397', 'entrance_id': '105397', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+12_+09', 'plan_x': '431.790000000', 'plan_z': '2597.540000000', 'game_x': '3265.790039062', 'game_y': '0.870000005', 'game_z': '2379.540039062', 'angle_rad': '-2.498438846', 'sx': '0.853888873', 'sy': '0.983820975', 'sz': '0.879310363', 'threshold_x': '3268.490029602', 'threshold_z': '2375.937445984', 'outward_x': '0.599722123', 'outward_z': '-0.800208333', 'shell_width': '14.208710848', 'shell_depth': '9.004138116', 'ground_storey_height': '3.965782350', 'upper_storey_height': '3.059683232', 'storeys': '2', 'door_width': '1.929788853', 'door_height': '2.697637113', 'door_local_x': '0.000000000', 'door_local_z': '4.502069058', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=62
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
