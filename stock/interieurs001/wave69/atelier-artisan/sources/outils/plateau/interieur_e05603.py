"""E05603 — Maison-atelier de coffrets à couvercle à deux arches ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E05603', 'entrance_id': '105603', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+09', 'plan_x': '548.210000000', 'plan_z': '2630.060000000', 'game_x': '3382.209960938', 'game_y': '0.829999983', 'game_z': '2412.060058594', 'angle_rad': '-2.456201878', 'sx': '1.297222241', 'sy': '0.951960444', 'sz': '0.968103461', 'threshold_x': '3385.347424622', 'threshold_z': '2408.222729492', 'outward_x': '0.632975587', 'outward_z': '-0.774171755', 'shell_width': '21.585778092', 'shell_depth': '9.913379444', 'ground_storey_height': '3.557476181', 'upper_storey_height': '2.960596982', 'storeys': '3', 'door_width': '2.931722265', 'door_height': '2.610275539', 'door_local_x': '0.000000000', 'door_local_z': '4.956689722', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=85
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
