"""E07000 — Cadrans de pierre des jardins ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E07000', 'entrance_id': '107000', 'model': 'Rue0', 'bank': 'ville', 'role_hint': 'Cadran', 'roof': 'ardoise', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+10', 'plan_x': '-315.170000000', 'plan_z': '2863.090000000', 'game_x': '2518.830078125', 'game_y': '0.539999962', 'game_z': '2645.090087891', 'angle_rad': '-2.755874883', 'sx': '0.706666659', 'sy': '0.941962600', 'sz': '0.999999997', 'threshold_x': '2520.756346283', 'threshold_z': '2640.346261292', 'outward_x': '0.376224269', 'outward_z': '-0.926528628', 'shell_width': '11.758933201', 'shell_depth': '10.239999965', 'ground_storey_height': '3.749011147', 'upper_storey_height': '2.929503685', 'storeys': '2', 'door_width': '1.312986652', 'door_height': '2.514098179', 'door_local_x': '0.000000000', 'door_local_z': '5.119999982', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=148
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
