"""E05862 — Maison-atelier de montage de bougeoirs à plateaux à étages ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E05862', 'entrance_id': '105862', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+17_+09', 'plan_x': '1653.940000000', 'plan_z': '2672.590000000', 'game_x': '4487.939941406', 'game_y': '0.779999971', 'game_z': '2454.590087891', 'angle_rad': '0.276285620', 'sx': '1.025555564', 'sy': '1.090465188', 'sz': '1.167241322', 'threshold_x': '4486.309708862', 'threshold_z': '2460.339714966', 'outward_x': '-0.272784026', 'outward_z': '0.962075296', 'shell_width': '17.065244579', 'shell_depth': '11.952551134', 'ground_storey_height': '4.175391205', 'upper_storey_height': '3.391346735', 'storeys': '2', 'door_width': '2.317755574', 'door_height': '2.990055546', 'door_local_x': '0.000000000', 'door_local_z': '5.976275567', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=97
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
