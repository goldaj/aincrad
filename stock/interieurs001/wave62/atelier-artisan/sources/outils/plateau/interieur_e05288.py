"""E05288 — Maison-atelier de tournage de petites colonnes à deux godrons ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E05288', 'entrance_id': '105288', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+09', 'plan_x': '-1663.220000000', 'plan_z': '2579.090000000', 'game_x': '1170.780029297', 'game_y': '0.889999986', 'game_z': '2361.090087891', 'angle_rad': '-2.487792310', 'sx': '0.813333333', 'sy': '1.025184751', 'sz': '1.071551709', 'threshold_x': '1174.116864929', 'threshold_z': '2356.735147400', 'outward_x': '0.608207420', 'outward_z': '-0.793778139', 'shell_width': '13.533866663', 'shell_depth': '10.972689500', 'ground_storey_height': '3.681438439', 'upper_storey_height': '3.188324574', 'storeys': '3', 'door_width': '1.838133333', 'door_height': '2.811056586', 'door_local_x': '0.000000000', 'door_local_z': '5.486344750', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=72
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
