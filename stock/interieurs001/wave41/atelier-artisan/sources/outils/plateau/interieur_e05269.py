"""E05269 — Maison-atelier de montage des petits supports de louche à crochet ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E05269', 'entrance_id': '105269', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+13_+09', 'plan_x': '601.500000000', 'plan_z': '2576.620000000', 'game_x': '3435.500000000', 'game_y': '0.895519972', 'game_z': '2358.620117188', 'angle_rad': '0.639314083', 'sx': '0.904444457', 'sy': '1.028294444', 'sz': '1.000862097', 'threshold_x': '3432.442543335', 'threshold_z': '2362.732485962', 'outward_x': '-0.596645130', 'outward_z': '0.802505196', 'shell_width': '15.049955759', 'shell_depth': '10.248827874', 'ground_storey_height': '4.145054904', 'upper_storey_height': '3.197995721', 'storeys': '2', 'door_width': '2.044044472', 'door_height': '2.819583366', 'door_local_x': '0.000000000', 'door_local_z': '5.124413937', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=64
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
