"""E06744 — Maison-atelier de fuseaux à bande et trois petits nœuds ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E06744', 'entrance_id': '106744', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+10', 'plan_x': '-1678.530000000', 'plan_z': '2817.200000000', 'game_x': '1155.469970703', 'game_y': '0.599999964', 'game_z': '2599.199951172', 'angle_rad': '0.588001424', 'sx': '0.876111131', 'sy': '1.031478643', 'sz': '1.168103429', 'threshold_x': '1152.152486877', 'threshold_z': '2604.176189575', 'outward_x': '-0.554699215', 'outward_z': '0.832050949', 'shell_width': '14.578489212', 'shell_depth': '11.961379115', 'ground_storey_height': '3.854635690', 'upper_storey_height': '3.207898581', 'storeys': '3', 'door_width': '1.980011155', 'door_height': '2.828314440', 'door_local_x': '0.000000000', 'door_local_z': '5.980689557', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=172
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
