"""E05567 — Maison-atelier de montage de petits supports de vaisselle à quatre bras ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E05567', 'entrance_id': '105567', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+09', 'plan_x': '-1929.020000000', 'plan_z': '2623.540000000', 'game_x': '904.979980469', 'game_y': '0.837839961', 'game_z': '2405.540039062', 'angle_rad': '-0.242251699', 'sx': '1.009444463', 'sy': '0.994721472', 'sz': '0.826724166', 'threshold_x': '905.995390015', 'threshold_z': '2409.649269409', 'outward_x': '0.239889182', 'outward_z': '0.970800278', 'shell_width': '16.797155857', 'shell_depth': '8.465655459', 'ground_storey_height': '4.009722255', 'upper_storey_height': '3.093583779', 'storeys': '2', 'door_width': '2.281344485', 'door_height': '2.727526277', 'door_local_x': '0.000000000', 'door_local_z': '4.232827730', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=82
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
