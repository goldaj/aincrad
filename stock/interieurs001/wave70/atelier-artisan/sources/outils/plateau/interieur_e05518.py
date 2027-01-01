"""E05518 — Maison-atelier de chandeliers à trois coupelles et barre commune ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E05518', 'entrance_id': '105518', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+09', 'plan_x': '-1892.190000000', 'plan_z': '2616.080000000', 'game_x': '941.809997559', 'game_y': '0.847679973', 'game_z': '2398.080078125', 'angle_rad': '-0.167726136', 'sx': '0.758333327', 'sy': '1.059517384', 'sz': '0.986206872', 'threshold_x': '942.652945175', 'threshold_z': '2403.058598938', 'outward_x': '0.166940828', 'outward_z': '0.985966916', 'shell_width': '12.618666558', 'shell_depth': '10.098758373', 'ground_storey_height': '3.959416462', 'upper_storey_height': '3.295099063', 'storeys': '3', 'door_width': '1.713833319', 'door_height': '2.905196666', 'door_local_x': '0.000000000', 'door_local_z': '5.049379187', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=141
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
