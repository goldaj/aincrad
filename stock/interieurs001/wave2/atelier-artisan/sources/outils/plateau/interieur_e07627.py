"""E07627 — Sabliers des ateliers ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E07627', 'entrance_id': '107627', 'model': 'Rue0', 'bank': 'ville', 'role_hint': 'Cadran', 'roof': 'ardoise', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+10', 'plan_x': '2094.910000000', 'plan_z': '2972.000000000', 'game_x': '4928.910156250', 'game_y': '0.409999996', 'game_z': '2754.000000000', 'angle_rad': '0.263893772', 'sx': '1.205000020', 'sy': '1.020926595', 'sz': '1.036206879', 'threshold_x': '4927.526293182', 'threshold_z': '2759.121715698', 'outward_x': '-0.260841496', 'outward_z': '0.965381642', 'shell_width': '20.051200338', 'shell_depth': '10.610758443', 'ground_storey_height': '4.063287847', 'upper_storey_height': '3.175081710', 'storeys': '2', 'door_width': '2.238890038', 'door_height': '2.724853081', 'door_local_x': '0.000000000', 'door_local_z': '5.305379221', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=226
ROLE_INDEX=33
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
