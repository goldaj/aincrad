"""E08068 — Atelier des jardinières circulaires ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E08068', 'entrance_id': '108068', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+11', 'plan_x': '793.640000000', 'plan_z': '3056.050000000', 'game_x': '3627.639892578', 'game_y': '0.299999982', 'game_z': '2838.050048828', 'angle_rad': '2.925695415', 'sx': '0.768333332', 'sy': '0.997644126', 'sz': '1.156034472', 'threshold_x': '3626.371923370', 'threshold_z': '2832.268562012', 'outward_x': '-0.214223923', 'outward_z': '-0.976784578', 'shell_width': '12.785066644', 'shell_depth': '11.837792990', 'ground_storey_height': '3.819979360', 'upper_storey_height': '3.102673233', 'storeys': '2', 'door_width': '1.736433330', 'door_height': '2.735540195', 'door_local_x': '0.000000000', 'door_local_z': '5.918896495', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=182
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
