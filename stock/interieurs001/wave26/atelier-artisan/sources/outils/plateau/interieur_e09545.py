"""E09545 — Maison-atelier de montage de petits pendentifs à rosette ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E09545', 'entrance_id': '109545', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+19_+11', 'plan_x': '2220.070000000', 'plan_z': '3284.090000000', 'game_x': '5054.069824219', 'game_y': '0.015640000', 'game_z': '3066.090087891', 'angle_rad': '2.704213143', 'sx': '1.306111072', 'sy': '1.072499514', 'sz': '1.133620663', 'threshold_x': '5051.611382294', 'threshold_z': '3060.832324219', 'outward_x': '-0.423567113', 'outward_z': '-0.905864725', 'shell_width': '21.733688235', 'shell_depth': '11.608275587', 'ground_storey_height': '3.851345753', 'upper_storey_height': '3.335473487', 'storeys': '3', 'door_width': '2.951811022', 'door_height': '2.940793666', 'door_local_x': '0.000000000', 'door_local_z': '5.804137794', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=314
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
