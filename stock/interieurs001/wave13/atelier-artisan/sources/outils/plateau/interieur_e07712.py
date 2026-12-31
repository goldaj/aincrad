"""E07712 — Atelier des boîtes à correspondance roulée ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E07712', 'entrance_id': '107712', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+10', 'plan_x': '-937.310000000', 'plan_z': '2988.130000000', 'game_x': '1896.689941406', 'game_y': '0.379999995', 'game_z': '2770.129882812', 'angle_rad': '2.773502706', 'sx': '1.109999957', 'sy': '1.083206415', 'sz': '0.936206906', 'threshold_x': '1894.965120697', 'threshold_z': '2765.657581482', 'outward_x': '-0.359833979', 'outward_z': '-0.933016349', 'shell_width': '18.470399290', 'shell_depth': '9.586758716', 'ground_storey_height': '4.047942374', 'upper_storey_height': '3.368771951', 'storeys': '3', 'door_width': '2.508599904', 'door_height': '2.970151990', 'door_local_x': '0.000000000', 'door_local_z': '4.793379358', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=203
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
