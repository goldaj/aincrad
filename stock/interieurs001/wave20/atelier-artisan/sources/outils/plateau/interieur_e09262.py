"""E09262 — Atelier des petits mobiles de cloches de tissu ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E09262', 'entrance_id': '109262', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+11', 'plan_x': '1932.190000000', 'plan_z': '3245.310000000', 'game_x': '4766.189941406', 'game_y': '0.060759999', 'game_z': '3027.310058594', 'angle_rad': '-2.685189038', 'sx': '0.841111109', 'sy': '1.091518044', 'sz': '1.239655174', 'threshold_x': '4768.987223511', 'threshold_z': '3021.612685547', 'outward_x': '0.440722693', 'outward_z': '-0.897643307', 'shell_width': '13.996088846', 'shell_depth': '12.694068978', 'ground_storey_height': '4.179422592', 'upper_storey_height': '3.394621118', 'storeys': '2', 'door_width': '1.900911105', 'door_height': '2.992942478', 'door_local_x': '0.000000000', 'door_local_z': '6.347034489', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=333
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
