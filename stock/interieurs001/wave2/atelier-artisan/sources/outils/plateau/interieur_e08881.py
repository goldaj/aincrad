"""E08881 — Tapis des étoiles ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E08881', 'entrance_id': '108881', 'model': 'Rue2', 'bank': 'ville', 'role_hint': 'Drap', 'roof': 'pots', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+09_+11', 'plan_x': '-293.340000000', 'plan_z': '3190.090000000', 'game_x': '2540.659912109', 'game_y': '0.140000001', 'game_z': '2972.090087891', 'angle_rad': '-2.848551861', 'sx': '0.956666670', 'sy': '1.090335250', 'sz': '0.894827607', 'threshold_x': '2541.983350677', 'threshold_z': '2967.703880920', 'outward_x': '0.288864720', 'outward_z': '-0.957369925', 'shell_width': '15.918933397', 'shell_depth': '9.163034700', 'ground_storey_height': '4.167261325', 'upper_storey_height': '3.390942627', 'storeys': '2', 'door_width': '1.777486674', 'door_height': '2.910104782', 'door_local_x': '0.000000000', 'door_local_z': '4.581517350', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=307
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
