"""E05926 — Maison-atelier de chandeliers à deux coupelles et anneau ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E05926', 'entrance_id': '105926', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+17_+09', 'plan_x': '1696.720000000', 'plan_z': '2682.780000000', 'game_x': '4530.720214844', 'game_y': '0.769999981', 'game_z': '2464.780029297', 'angle_rad': '-2.930407804', 'sx': '0.829444430', 'sy': '0.994951844', 'sz': '0.958620662', 'threshold_x': '4531.749051666', 'threshold_z': '2459.980934448', 'outward_x': '0.209618573', 'outward_z': '-0.977783235', 'shell_width': '13.801955313', 'shell_depth': '9.816275582', 'ground_storey_height': '3.718135042', 'upper_storey_height': '3.094300236', 'storeys': '3', 'door_width': '1.874544411', 'door_height': '2.728157957', 'door_local_x': '0.000000000', 'door_local_z': '4.908137791', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=64
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
