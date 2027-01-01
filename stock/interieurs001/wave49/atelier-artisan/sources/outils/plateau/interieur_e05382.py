"""E05382 — Maison-atelier de montage de supports de louche à tige coudée ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E05382', 'entrance_id': '105382', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+09', 'plan_x': '-2038.540000000', 'plan_z': '2594.060000000', 'game_x': '795.460021973', 'game_y': '0.875760019', 'game_z': '2376.060058594', 'angle_rad': '-0.205774318', 'sx': '1.011666669', 'sy': '1.117107272', 'sz': '1.061206928', 'threshold_x': '796.570198288', 'threshold_z': '2381.378810425', 'outward_x': '0.204325203', 'outward_z': '0.978903065', 'shell_width': '16.834133368', 'shell_depth': '10.866758945', 'ground_storey_height': '4.174629876', 'upper_storey_height': '3.474203616', 'storeys': '3', 'door_width': '2.286366671', 'door_height': '3.063108140', 'door_local_x': '0.000000000', 'door_local_z': '5.433379472', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=80
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
