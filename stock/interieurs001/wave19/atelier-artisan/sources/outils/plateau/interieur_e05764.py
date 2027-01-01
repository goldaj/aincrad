"""E05764 — Atelier des fabricants de ronds de table gravés ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E05764', 'entrance_id': '105764', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+19_+09', 'plan_x': '2236.160000000', 'plan_z': '2656.280000000', 'game_x': '5070.160156250', 'game_y': '0.796879947', 'game_z': '2438.280029297', 'angle_rad': '-2.876826211', 'sx': '1.412222277', 'sy': '1.069701910', 'sz': '1.264655166', 'threshold_x': '5071.854568329', 'threshold_z': '2432.030626221', 'outward_x': '0.261683856', 'outward_z': '-0.965153645', 'shell_width': '23.499378698', 'shell_depth': '12.950068896', 'ground_storey_height': '3.997476038', 'upper_storey_height': '3.326772940', 'storeys': '3', 'door_width': '3.191622347', 'door_height': '2.933122637', 'door_local_x': '0.000000000', 'door_local_z': '6.475034448', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=96
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
