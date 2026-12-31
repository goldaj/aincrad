"""E06311 — Atelier des pots à rainures décoratives ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E06311', 'entrance_id': '106311', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+09', 'plan_x': '522.000000000', 'plan_z': '2745.910000000', 'game_x': '3356.000000000', 'game_y': '0.680000007', 'game_z': '2527.909912109', 'angle_rad': '0.751189703', 'sx': '1.129444424', 'sy': '0.974463701', 'sz': '1.137931020', 'threshold_x': '3352.023562622', 'threshold_z': '2532.168154907', 'outward_x': '-0.682508770', 'outward_z': '0.730877404', 'shell_width': '18.793955222', 'shell_depth': '11.652413646', 'ground_storey_height': '3.928063180', 'upper_storey_height': '3.030582111', 'storeys': '2', 'door_width': '2.552544399', 'door_height': '2.671979469', 'door_local_x': '0.000000000', 'door_local_z': '5.826206823', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=72
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
