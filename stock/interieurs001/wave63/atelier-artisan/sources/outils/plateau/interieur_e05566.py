"""E05566 — Maison-atelier de plaques à relief en trois rayons incurvés ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E05566', 'entrance_id': '105566', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+09', 'plan_x': '-2078.480000000', 'plan_z': '2623.420000000', 'game_x': '755.520019531', 'game_y': '0.838319957', 'game_z': '2405.419921875', 'angle_rad': '-0.191986219', 'sx': '1.137222215', 'sy': '1.098907948', 'sz': '0.841379328', 'threshold_x': '756.341998367', 'threshold_z': '2409.648636475', 'outward_x': '0.190808996', 'outward_z': '0.981627183', 'shell_width': '18.923377653', 'shell_depth': '8.615724316', 'ground_storey_height': '3.946178440', 'upper_storey_height': '3.417603717', 'storeys': '3', 'door_width': '2.570122205', 'door_height': '3.013205592', 'door_local_x': '0.000000000', 'door_local_z': '4.307862158', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=81
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
