"""E09663 — Atelier des suspensions de feuilles en tissu ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E09663', 'entrance_id': '109663', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+12', 'plan_x': '-794.830000000', 'plan_z': '3301.580000000', 'game_x': '2039.170043945', 'game_y': '0.000000000', 'game_z': '3083.580078125', 'angle_rad': '0.338768413', 'sx': '0.702777789', 'sy': '0.981517494', 'sz': '0.829310323', 'threshold_x': '2037.758965912', 'threshold_z': '3087.584820251', 'outward_x': '-0.332325755', 'outward_z': '0.943164669', 'shell_width': '11.694222412', 'shell_depth': '8.492137709', 'ground_storey_height': '3.956497017', 'upper_storey_height': '3.052519405', 'storeys': '2', 'door_width': '1.588277804', 'door_height': '2.691320968', 'door_local_x': '0.000000000', 'door_local_z': '4.246068854', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=346
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
