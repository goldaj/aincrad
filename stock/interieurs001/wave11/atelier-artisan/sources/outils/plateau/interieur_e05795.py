"""E05795 — Atelier des attaches de boîtes à thé ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E05795', 'entrance_id': '105795', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+09', 'plan_x': '-927.960000000', 'plan_z': '2661.940000000', 'game_x': '1906.040039062', 'game_y': '0.789999962', 'game_z': '2443.939941406', 'angle_rad': '-0.666366708', 'sx': '1.395000017', 'sy': '1.078359604', 'sz': '1.028448285', 'threshold_x': '1909.294919739', 'threshold_z': '2448.079129333', 'outward_x': '0.618134041', 'outward_z': '0.786072711', 'shell_width': '23.212800290', 'shell_depth': '10.531310443', 'ground_storey_height': '3.872389338', 'upper_storey_height': '3.353698368', 'storeys': '3', 'door_width': '3.152700039', 'door_height': '2.956862034', 'door_local_x': '0.000000000', 'door_local_z': '5.265655222', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=116
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
