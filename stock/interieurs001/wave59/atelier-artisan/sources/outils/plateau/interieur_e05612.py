"""E05612 — Maison-atelier de plaques à relief en deux chevrons ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E05612', 'entrance_id': '105612', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+17_+09', 'plan_x': '1580.440000000', 'plan_z': '2631.280000000', 'game_x': '4414.439941406', 'game_y': '0.829999983', 'game_z': '2413.280029297', 'angle_rad': '0.286932137', 'sx': '1.164999972', 'sy': '1.166130304', 'sz': '1.125862064', 'threshold_x': '4412.808548279', 'threshold_z': '2418.808774414', 'outward_x': '-0.283011123', 'outward_z': '0.959116627', 'shell_width': '19.385599538', 'shell_depth': '11.528827539', 'ground_storey_height': '4.187573923', 'upper_storey_height': '3.626665246', 'storeys': '3', 'door_width': '2.632899937', 'door_height': '3.197529294', 'door_local_x': '0.000000000', 'door_local_z': '5.764413770', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=127
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
