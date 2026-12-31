"""E05171 — Atelier des essences de bois ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E05171', 'entrance_id': '105171', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+09', 'plan_x': '718.190000000', 'plan_z': '2561.690000000', 'game_x': '3552.189941406', 'game_y': '0.919999957', 'game_z': '2343.689941406', 'angle_rad': '-0.535467004', 'sx': '0.806111122', 'sy': '1.070232749', 'sz': '1.029310368', 'threshold_x': '3554.878955994', 'threshold_z': '2348.222361145', 'outward_x': '0.510242733', 'outward_z': '0.860030438', 'shell_width': '13.413689066', 'shell_depth': '10.540138166', 'ground_storey_height': '3.843205802', 'upper_storey_height': '3.328423849', 'storeys': '3', 'door_width': '1.821811135', 'door_height': '2.934578198', 'door_local_x': '0.000000000', 'door_local_z': '5.270069083', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=41
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
