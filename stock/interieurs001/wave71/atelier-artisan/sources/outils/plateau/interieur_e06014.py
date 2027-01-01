"""E06014 — Maison-atelier de plaques en relief à six pétales ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E06014', 'entrance_id': '106014', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+09', 'plan_x': '-846.030000000', 'plan_z': '2696.610000000', 'game_x': '1987.969970703', 'game_y': '0.745559990', 'game_z': '2478.610107422', 'angle_rad': '-2.693043025', 'sx': '1.183888906', 'sy': '1.018680811', 'sz': '1.143965532', 'threshold_x': '1990.509956818', 'threshold_z': '2473.332406006', 'outward_x': '0.433659094', 'outward_z': '-0.901077017', 'shell_width': '19.699911396', 'shell_depth': '11.714207049', 'ground_storey_height': '3.806810190', 'upper_storey_height': '3.168097322', 'storeys': '3', 'door_width': '2.675588928', 'door_height': '2.793222784', 'door_local_x': '0.000000000', 'door_local_z': '5.857103525', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=44
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
