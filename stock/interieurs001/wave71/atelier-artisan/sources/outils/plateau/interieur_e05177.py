"""E05177 — Maison-atelier de coffrets à devanture à trois arcs ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E05177', 'entrance_id': '105177', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+09', 'plan_x': '-1218.430000000', 'plan_z': '2562.480000000', 'game_x': '1615.569946289', 'game_y': '0.919999957', 'game_z': '2344.479980469', 'angle_rad': '2.393544538', 'sx': '0.842222194', 'sy': '0.996348441', 'sz': '1.018103456', 'threshold_x': '1612.024226379', 'threshold_z': '2340.658985291', 'outward_x': '-0.680209291', 'outward_z': '-0.733017954', 'shell_width': '14.014577306', 'shell_depth': '10.425379385', 'ground_storey_height': '3.577887250', 'upper_storey_height': '3.098643650', 'storeys': '3', 'door_width': '1.903422158', 'door_height': '2.731987424', 'door_local_x': '0.000000000', 'door_local_z': '5.212689692', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=47
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
