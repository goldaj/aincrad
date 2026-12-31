"""E07520 — Atelier des rubans étoilés ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E07520', 'entrance_id': '107520', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+17_+10', 'plan_x': '1671.670000000', 'plan_z': '2952.500000000', 'game_x': '4505.669921875', 'game_y': '0.429999977', 'game_z': '2734.500000000', 'angle_rad': '2.888868986', 'sx': '1.337222213', 'sy': '1.046965361', 'sz': '1.242241377', 'threshold_x': '4504.079585571', 'threshold_z': '2728.341758423', 'outward_x': '-0.250042034', 'outward_z': '-0.968234982', 'shell_width': '22.251377625', 'shell_depth': '12.720551699', 'ground_storey_height': '3.759652610', 'upper_storey_height': '3.256062272', 'storeys': '3', 'door_width': '3.022122201', 'door_height': '2.870779019', 'door_local_x': '0.000000000', 'door_local_z': '6.360275849', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=161
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
