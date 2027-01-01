"""E06471 — Maison-atelier de glaçage de vases à gorge double ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E06471', 'entrance_id': '106471', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+09', 'plan_x': '-1673.180000000', 'plan_z': '2772.560000000', 'game_x': '1160.819946289', 'game_y': '0.651759982', 'game_z': '2554.560058594', 'angle_rad': '0.654672997', 'sx': '1.099999969', 'sy': '0.994026840', 'sz': '1.229310338', 'threshold_x': '1156.987488403', 'threshold_z': '2559.552810364', 'outward_x': '-0.608899881', 'outward_z': '0.793247083', 'shell_width': '18.303999483', 'shell_depth': '12.588137858', 'ground_storey_height': '3.806128769', 'upper_storey_height': '3.091423472', 'storeys': '2', 'door_width': '2.485999930', 'door_height': '2.725621595', 'door_local_x': '0.000000000', 'door_local_z': '6.294068929', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=135
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
