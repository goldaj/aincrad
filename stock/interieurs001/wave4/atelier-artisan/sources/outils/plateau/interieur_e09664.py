"""E09664 — Cadrans et balanciers décoratifs ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E09664', 'entrance_id': '109664', 'model': 'Rue0', 'bank': 'ville', 'role_hint': 'Cadran', 'roof': 'ardoise', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+12_+12', 'plan_x': '313.130000000', 'plan_z': '3301.640000000', 'game_x': '3147.129882812', 'game_y': '0.000000000', 'game_z': '3083.639892578', 'angle_rad': '0.030717796', 'sx': '1.421666628', 'sy': '0.973885715', 'sz': '1.119827576', 'threshold_x': '3146.953789501', 'threshold_z': '3089.370704956', 'outward_x': '-0.030712966', 'outward_z': '0.999528246', 'shell_width': '23.656532693', 'shell_depth': '11.467034380', 'ground_storey_height': '3.876065146', 'upper_storey_height': '3.028784574', 'storeys': '2', 'door_width': '2.641456595', 'door_height': '2.599300973', 'door_local_x': '0.000000000', 'door_local_z': '5.733517190', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=369
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
