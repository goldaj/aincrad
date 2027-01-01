"""E09861 — Maison-atelier de montage des petits plateaux de petit déjeuner ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E09861', 'entrance_id': '109861', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+12', 'plan_x': '708.140000000', 'plan_z': '3332.780000000', 'game_x': '3542.139892578', 'game_y': '-0.039999999', 'game_z': '3114.780029297', 'angle_rad': '-2.818357674', 'sx': '0.705000003', 'sy': '0.958345175', 'sz': '1.219827555', 'threshold_x': '3544.123691559', 'threshold_z': '3108.857949829', 'outward_x': '0.317635666', 'outward_z': '-0.948212837', 'shell_width': '11.731200042', 'shell_depth': '12.491034164', 'ground_storey_height': '3.863089400', 'upper_storey_height': '2.980453494', 'storeys': '2', 'door_width': '1.593300006', 'door_height': '2.627782469', 'door_local_x': '0.000000000', 'door_local_z': '6.245517082', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=383
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
