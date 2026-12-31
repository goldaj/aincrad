"""E05256 — Atelier des petits cadres à montants arrondis ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E05256', 'entrance_id': '105256', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+09', 'plan_x': '-583.760000000', 'plan_z': '2574.450000000', 'game_x': '2250.239990234', 'game_y': '0.899999976', 'game_z': '2356.449951172', 'angle_rad': '-2.481683649', 'sx': '0.891111101', 'sy': '0.973070920', 'sz': '0.935344845', 'threshold_x': '2253.175841370', 'threshold_z': '2352.666438293', 'outward_x': '0.613044964', 'outward_z': '-0.790048019', 'shell_width': '14.828088715', 'shell_depth': '9.577931215', 'ground_storey_height': '3.725888551', 'upper_storey_height': '3.026250560', 'storeys': '2', 'door_width': '2.013911088', 'door_height': '2.668160461', 'door_local_x': '0.000000000', 'door_local_z': '4.788965607', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=18
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
