"""E09750 — Maison-atelier de plateaux à thé avec deux tasses fines ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E09750', 'entrance_id': '109750', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+12_+12', 'plan_x': '445.560000000', 'plan_z': '3315.330000000', 'game_x': '3279.560058594', 'game_y': '-0.019320000', 'game_z': '3097.330078125', 'angle_rad': '-2.856754916', 'sx': '0.722222221', 'sy': '1.000087023', 'sz': '0.876724154', 'threshold_x': '3280.821426926', 'threshold_z': '3093.022117615', 'outward_x': '0.281001731', 'outward_z': '-0.959707261', 'shell_width': '12.017777764', 'shell_depth': '8.977655335', 'ground_storey_height': '3.829333210', 'upper_storey_height': '3.110270641', 'storeys': '2', 'door_width': '1.632222220', 'door_height': '2.742238616', 'door_local_x': '0.000000000', 'door_local_z': '4.488827667', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=358
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
