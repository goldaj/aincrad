"""E06316 — Maison-atelier de tasses à anse à deux points et petite perle ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E06316', 'entrance_id': '106316', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+09', 'plan_x': '-937.750000000', 'plan_z': '2746.710000000', 'game_x': '1896.250000000', 'game_y': '0.680000007', 'game_z': '2528.709960938', 'angle_rad': '0.131772357', 'sx': '0.692777793', 'sy': '1.005861163', 'sz': '1.128448330', 'threshold_x': '1895.490866165', 'threshold_z': '2534.437527466', 'outward_x': '-0.131391340', 'outward_z': '0.991330578', 'shell_width': '11.527822471', 'shell_depth': '11.555310903', 'ground_storey_height': '3.758903167', 'upper_storey_height': '3.128228217', 'storeys': '3', 'door_width': '1.565677812', 'door_height': '2.758071309', 'door_local_x': '0.000000000', 'door_local_z': '5.777655451', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=88
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
