"""E07585 — Trousses à cordons des marcheurs ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E07585', 'entrance_id': '107585', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+10', 'plan_x': '669.660000000', 'plan_z': '2964.460000000', 'game_x': '3503.659912109', 'game_y': '0.414159983', 'game_z': '2746.459960938', 'angle_rad': '-0.209090426', 'sx': '1.222222272', 'sy': '1.103596210', 'sz': '1.157758580', 'threshold_x': '3504.890331268', 'threshold_z': '2752.258579712', 'outward_x': '0.207570222', 'outward_z': '0.978220120', 'shell_width': '20.337778599', 'shell_depth': '11.855447861', 'ground_storey_height': '3.963013992', 'upper_storey_height': '3.432184215', 'storeys': '3', 'door_width': '2.762222334', 'door_height': '3.026060809', 'door_local_x': '0.000000000', 'door_local_z': '5.927723931', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=173
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
