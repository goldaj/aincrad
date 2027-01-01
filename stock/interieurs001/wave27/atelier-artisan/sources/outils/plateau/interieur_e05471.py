"""E05471 — Maison-atelier de montage de supports de cloche à pied ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E05471', 'entrance_id': '105471', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+09_+09', 'plan_x': '-505.610000000', 'plan_z': '2609.340000000', 'game_x': '2328.389892578', 'game_y': '0.859999955', 'game_z': '2391.340087891', 'angle_rad': '-2.457598115', 'sx': '1.431111108', 'sy': '0.974193156', 'sz': '0.925862076', 'threshold_x': '2331.385331726', 'threshold_z': '2387.666007385', 'outward_x': '0.631894043', 'outward_z': '-0.775054784', 'shell_width': '23.813688831', 'shell_depth': '9.480827654', 'ground_storey_height': '3.640559823', 'upper_storey_height': '3.029740714', 'storeys': '3', 'door_width': '3.234311103', 'door_height': '2.671237633', 'door_local_x': '0.000000000', 'door_local_z': '4.740413827', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=83
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
