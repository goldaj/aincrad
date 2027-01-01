"""E05056 — Maison-atelier de montage de coffres à charnières bois ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E05056', 'entrance_id': '105056', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+19_+09', 'plan_x': '2223.000000000', 'plan_z': '2542.970000000', 'game_x': '5057.000000000', 'game_y': '0.939999998', 'game_z': '2324.969970703', 'angle_rad': '-2.876128080', 'sx': '0.899444456', 'sy': '1.150146246', 'sz': '1.142241369', 'threshold_x': '5058.534339600', 'threshold_z': '2319.326555786', 'outward_x': '0.262357596', 'outward_z': '-0.964970721', 'shell_width': '14.966755746', 'shell_depth': '11.696551617', 'ground_storey_height': '4.130175169', 'upper_storey_height': '3.576954825', 'storeys': '3', 'door_width': '2.032744470', 'door_height': '3.153701006', 'door_local_x': '0.000000000', 'door_local_z': '5.848275808', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=12
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
