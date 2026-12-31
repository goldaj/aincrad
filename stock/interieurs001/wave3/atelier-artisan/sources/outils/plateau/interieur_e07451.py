"""E07451 — Dés et plateaux du foyer ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E07451', 'entrance_id': '107451', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+10', 'plan_x': '1084.350000000', 'plan_z': '2939.720000000', 'game_x': '3918.350097656', 'game_y': '0.449999988', 'game_z': '2721.719970703', 'angle_rad': '3.063227365', 'sx': '0.783333308', 'sy': '0.998179853', 'sz': '0.997413808', 'threshold_x': '3917.950314560', 'threshold_z': '2716.628884583', 'outward_x': '-0.078285104', 'outward_z': '-0.996931012', 'shell_width': '13.034666246', 'shell_depth': '10.213517398', 'ground_storey_height': '4.023662987', 'upper_storey_height': '3.104339343', 'storeys': '2', 'door_width': '1.770333276', 'door_height': '2.737009157', 'door_local_x': '0.000000000', 'door_local_z': '5.106758699', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=266
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
