"""E09911 — Maison-atelier de fabrication des petites maquettes de ponton à deux rambardes ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E09911', 'entrance_id': '109911', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+12', 'plan_x': '854.980000000', 'plan_z': '3341.090000000', 'game_x': '3688.979980469', 'game_y': '-0.049999997', 'game_z': '3123.090087891', 'angle_rad': '2.592337536', 'sx': '0.930555574', 'sy': '1.072082758', 'sz': '1.170689678', 'threshold_x': '3685.850836487', 'threshold_z': '3117.977782288', 'outward_x': '-0.522052053', 'outward_z': '-0.852913626', 'shell_width': '15.484444753', 'shell_depth': '11.987862301', 'ground_storey_height': '4.105004880', 'upper_storey_height': '3.334177377', 'storeys': '2', 'door_width': '2.103055597', 'door_height': '2.939650922', 'door_local_x': '0.000000000', 'door_local_z': '5.993931151', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=336
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
