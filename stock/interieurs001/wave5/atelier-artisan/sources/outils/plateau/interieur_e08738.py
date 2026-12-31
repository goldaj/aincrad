"""E08738 — Bols verseurs de cuisine ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E08738', 'entrance_id': '108738', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+11', 'plan_x': '-1655.520000000', 'plan_z': '3167.970000000', 'game_x': '1178.479980469', 'game_y': '0.159999996', 'game_z': '2949.969970703', 'angle_rad': '0.207868710', 'sx': '0.819999994', 'sy': '1.029363513', 'sz': '0.925862048', 'threshold_x': '1177.501677704', 'threshold_z': '2954.608337402', 'outward_x': '-0.206374960', 'outward_z': '0.978472982', 'shell_width': '13.644799896', 'shell_depth': '9.480827377', 'ground_storey_height': '3.696444375', 'upper_storey_height': '3.201320525', 'storeys': '3', 'door_width': '1.853199986', 'door_height': '2.822514753', 'door_local_x': '0.000000000', 'door_local_z': '4.740413688', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=261
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
