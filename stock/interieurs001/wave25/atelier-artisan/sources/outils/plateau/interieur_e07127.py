"""E07127 — Maison-atelier de finition des dessous de plats matelassés ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E07127', 'entrance_id': '107127', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+10', 'plan_x': '-1125.440000000', 'plan_z': '2886.020000000', 'game_x': '1708.560058594', 'game_y': '0.509999990', 'game_z': '2668.020019531', 'angle_rad': '2.711369003', 'sx': '0.813888905', 'sy': '1.134612918', 'sz': '0.913793097', 'threshold_x': '1706.608727112', 'threshold_z': '2663.767749939', 'outward_x': '-0.417074083', 'outward_z': '-0.908872493', 'shell_width': '13.543111381', 'shell_depth': '9.357241311', 'ground_storey_height': '4.074394988', 'upper_storey_height': '3.528646175', 'storeys': '3', 'door_width': '1.839388926', 'door_height': '3.111108621', 'door_local_x': '0.000000000', 'door_local_z': '4.678620655', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=145
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
