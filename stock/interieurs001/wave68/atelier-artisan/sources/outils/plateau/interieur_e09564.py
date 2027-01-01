"""E09564 — Maison-atelier de boîtes à laine et petit peigne ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E09564', 'entrance_id': '109564', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+17_+11', 'plan_x': '1716.090000000', 'plan_z': '3286.250000000', 'game_x': '4550.089843750', 'game_y': '0.010000000', 'game_z': '3068.250000000', 'angle_rad': '-2.648362625', 'sx': '1.245000024', 'sy': '1.016995192', 'sz': '0.945689638', 'threshold_x': '4552.382369385', 'threshold_z': '3063.985187988', 'outward_x': '0.473473388', 'outward_z': '-0.880808124', 'shell_width': '20.716800406', 'shell_depth': '9.683861891', 'ground_storey_height': '3.800511031', 'upper_storey_height': '3.162855046', 'storeys': '3', 'door_width': '2.813700055', 'door_height': '2.788600815', 'door_local_x': '0.000000000', 'door_local_z': '4.841930946', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=344
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
