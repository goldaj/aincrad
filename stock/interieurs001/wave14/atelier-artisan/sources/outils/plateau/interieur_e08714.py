"""E08714 — Atelier des couvre-carnets à passants ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E08714', 'entrance_id': '108714', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+13_+11', 'plan_x': '679.350000000', 'plan_z': '3164.100000000', 'game_x': '3513.350097656', 'game_y': '0.165600002', 'game_z': '2946.100097656', 'angle_rad': '-0.131597821', 'sx': '1.392777818', 'sy': '0.963848293', 'sz': '1.242241433', 'threshold_x': '3514.184682388', 'threshold_z': '2952.405379639', 'outward_x': '0.131218315', 'outward_z': '0.991353496', 'shell_width': '23.175822893', 'shell_depth': '12.720552276', 'ground_storey_height': '3.601901070', 'upper_storey_height': '2.997568191', 'storeys': '3', 'door_width': '3.147677869', 'door_height': '2.642872019', 'door_local_x': '0.000000000', 'door_local_z': '6.360276138', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=334
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
