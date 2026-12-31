"""E05149 — Atelier des planchettes de découpe ovales ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E05149', 'entrance_id': '105149', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+11_+09', 'plan_x': '103.170000000', 'plan_z': '2557.400000000', 'game_x': '2937.169921875', 'game_y': '0.919999957', 'game_z': '2339.399902344', 'angle_rad': '2.627767728', 'sx': '1.212222286', 'sy': '1.053474426', 'sz': '0.969827584', 'threshold_x': '2934.729311218', 'threshold_z': '2335.075578003', 'outward_x': '-0.491511851', 'outward_z': '-0.870870886', 'shell_width': '20.171378835', 'shell_depth': '9.931034464', 'ground_storey_height': '4.033753578', 'upper_storey_height': '3.276305466', 'storeys': '2', 'door_width': '2.739622366', 'door_height': '2.888626877', 'door_local_x': '0.000000000', 'door_local_z': '4.965517232', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=19
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
