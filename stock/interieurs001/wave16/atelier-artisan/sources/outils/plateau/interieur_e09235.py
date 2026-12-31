"""E09235 — Atelier des garnitures de poignée de coffre ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E09235', 'entrance_id': '109235', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+11', 'plan_x': '757.720000000', 'plan_z': '3241.660000000', 'game_x': '3591.719970703', 'game_y': '0.070000000', 'game_z': '3023.659912109', 'angle_rad': '2.982767700', 'sx': '1.420555610', 'sy': '0.944364309', 'sz': '1.056034539', 'threshold_x': '3590.864826431', 'threshold_z': '3018.321067505', 'outward_x': '-0.158158059', 'outward_z': '-0.987413808', 'shell_width': '23.638045353', 'shell_depth': '10.813793680', 'ground_storey_height': '3.806732531', 'upper_storey_height': '2.936973002', 'storeys': '2', 'door_width': '3.210455679', 'door_height': '2.589446936', 'door_local_x': '0.000000000', 'door_local_z': '5.406896840', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=273
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
