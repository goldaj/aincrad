"""E05801 — Maison-atelier de tasses à anse haute et double pastille ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E05801', 'entrance_id': '105801', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+09', 'plan_x': '-1020.070000000', 'plan_z': '2662.430000000', 'game_x': '1813.930053711', 'game_y': '0.789999962', 'game_z': '2444.429931641', 'angle_rad': '-0.701098735', 'sx': '0.835555537', 'sy': '1.030543685', 'sz': '1.073275867', 'threshold_x': '1817.474756775', 'threshold_z': '2448.628979187', 'outward_x': '0.645057657', 'outward_z': '0.764133901', 'shell_width': '13.903644138', 'shell_depth': '10.990344873', 'ground_storey_height': '3.700682373', 'upper_storey_height': '3.204990860', 'storeys': '3', 'door_width': '1.888355514', 'door_height': '2.825750784', 'door_local_x': '0.000000000', 'door_local_z': '5.495172437', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=155
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
