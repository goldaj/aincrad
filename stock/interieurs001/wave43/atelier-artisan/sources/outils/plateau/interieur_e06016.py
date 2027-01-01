"""E06016 — Maison-atelier de montage des petits pots à poignée en arc ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E06016', 'entrance_id': '106016', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+03_+09', 'plan_x': '-1900.060000000', 'plan_z': '2697.410000000', 'game_x': '933.940002441', 'game_y': '0.742359996', 'game_z': '2479.409912109', 'angle_rad': '-0.236841192', 'sx': '1.057777726', 'sy': '1.049445629', 'sz': '1.035344769', 'threshold_x': '935.183784714', 'threshold_z': '2484.562895508', 'outward_x': '0.234633176', 'outward_z': '0.972083984', 'shell_width': '17.601421368', 'shell_depth': '10.601930437', 'ground_storey_height': '4.018327314', 'upper_storey_height': '3.263775907', 'storeys': '2', 'door_width': '2.390577662', 'door_height': '2.877579915', 'door_local_x': '0.000000000', 'door_local_z': '5.300965218', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=79
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
