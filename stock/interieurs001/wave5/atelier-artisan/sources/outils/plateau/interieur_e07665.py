"""E07665 — Pommes séchées du passage ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E07665', 'entrance_id': '107665', 'model': 'Rue5', 'bank': 'ville', 'role_hint': 'Fruit', 'roof': 'pots', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+10', 'plan_x': '-562.940000000', 'plan_z': '2978.580000000', 'game_x': '2271.060058594', 'game_y': '0.399999976', 'game_z': '2760.580078125', 'angle_rad': '0.358665159', 'sx': '0.971666636', 'sy': '1.027437687', 'sz': '0.893965517', 'threshold_x': '2269.453382416', 'threshold_z': '2764.865923157', 'outward_x': '-0.351024646', 'outward_z': '0.936366220', 'shell_width': '16.168532830', 'shell_depth': '9.154206897', 'ground_storey_height': '4.049131924', 'upper_storey_height': '3.195331206', 'storeys': '2', 'door_width': '1.805356610', 'door_height': '2.742231186', 'door_local_x': '0.000000000', 'door_local_z': '4.577103448', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=178
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
