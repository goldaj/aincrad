"""E09379 — Maison-atelier de boîtes à laine et fuseau en double ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E09379', 'entrance_id': '109379', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+09_+11', 'plan_x': '-349.380000000', 'plan_z': '3262.040000000', 'game_x': '2484.620117188', 'game_y': '0.049999997', 'game_z': '3044.040039062', 'angle_rad': '-2.798460912', 'sx': '1.394999955', 'sy': '1.024298310', 'sz': '1.025862060', 'threshold_x': '2486.387228241', 'threshold_z': '3039.093811340', 'outward_x': '0.336437916', 'outward_z': '-0.941705649', 'shell_width': '23.212799248', 'shell_depth': '10.504827491', 'ground_storey_height': '3.678255232', 'upper_storey_height': '3.185567745', 'storeys': '3', 'door_width': '3.152699898', 'door_height': '2.808625967', 'door_local_x': '0.000000000', 'door_local_z': '5.252413746', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=353
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
