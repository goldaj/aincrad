"""E09568 — Maison-atelier de montage des boîtes à laine et fuseau sur socle ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E09568', 'entrance_id': '109568', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+16_+11', 'plan_x': '1400.070000000', 'plan_z': '3287.090000000', 'game_x': '4234.069824219', 'game_y': '0.010000000', 'game_z': '3069.090087891', 'angle_rad': '0.365821017', 'sx': '0.984444442', 'sy': '1.092124581', 'sz': '1.258620705', 'threshold_x': '4231.764652405', 'threshold_z': '3075.107819824', 'outward_x': '-0.357716106', 'outward_z': '0.933830385', 'shell_width': '16.381155521', 'shell_depth': '12.888276024', 'ground_storey_height': '4.181745022', 'upper_storey_height': '3.396507448', 'storeys': '2', 'door_width': '2.224844440', 'door_height': '2.994605602', 'door_local_x': '0.000000000', 'door_local_z': '6.444138012', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=348
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
