"""E05683 — Maison-atelier de montage de petits supports de louche à deux bras ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E05683', 'entrance_id': '105683', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+09', 'plan_x': '522.440000000', 'plan_z': '2644.240000000', 'game_x': '3356.439941406', 'game_y': '0.815039992', 'game_z': '2426.239990234', 'angle_rad': '-2.476098574', 'sx': '0.854444454', 'sy': '0.996554375', 'sz': '0.912931028', 'threshold_x': '3359.326020203', 'threshold_z': '2422.563203735', 'outward_x': '0.617447857', 'outward_z': '-0.786611813', 'shell_width': '14.217955712', 'shell_depth': '9.348413722', 'ground_storey_height': '3.578626760', 'upper_storey_height': '3.099284105', 'storeys': '3', 'door_width': '1.931044466', 'door_height': '2.732552095', 'door_local_x': '0.000000000', 'door_local_z': '4.674206861', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=90
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
