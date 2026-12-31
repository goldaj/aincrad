"""E09120 — Atelier des petites pochettes à boutons ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E09120', 'entrance_id': '109120', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+15_+11', 'plan_x': '1101.800000000', 'plan_z': '3225.340000000', 'game_x': '3935.800048828', 'game_y': '0.090639994', 'game_z': '3007.340087891', 'angle_rad': '2.580469285', 'sx': '0.829999981', 'sy': '1.022199512', 'sz': '1.143965531', 'threshold_x': '3932.683263550', 'threshold_z': '3002.381125183', 'outward_x': '-0.532137642', 'outward_z': '-0.846657859', 'shell_width': '13.811199678', 'shell_depth': '11.714207033', 'ground_storey_height': '3.914001930', 'upper_storey_height': '3.179040481', 'storeys': '2', 'door_width': '1.875799956', 'door_height': '2.802871061', 'door_local_x': '0.000000000', 'door_local_z': '5.857103517', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=255
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
