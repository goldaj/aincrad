"""E08119 — Atelier des croustilles de pain ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E08119', 'entrance_id': '108119', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+13_+11', 'plan_x': '740.330000000', 'plan_z': '3064.050000000', 'game_x': '3574.330078125', 'game_y': '0.295800000', 'game_z': '2846.050048828', 'angle_rad': '-0.140848081', 'sx': '1.269999953', 'sy': '1.073906183', 'sz': '1.228448280', 'threshold_x': '3575.213037796', 'threshold_z': '2852.277419434', 'outward_x': '0.140382847', 'outward_z': '0.990097296', 'shell_width': '21.132799223', 'shell_depth': '12.579310385', 'ground_storey_height': '4.111986776', 'upper_storey_height': '3.339848230', 'storeys': '2', 'door_width': '2.870199895', 'door_height': '2.944650754', 'door_local_x': '0.000000000', 'door_local_z': '6.289655192', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=277
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
