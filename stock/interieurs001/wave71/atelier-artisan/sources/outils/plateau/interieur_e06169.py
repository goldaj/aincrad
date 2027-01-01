"""E06169 — Maison-atelier de chandeliers à trois coupelles et deux branches ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E06169', 'entrance_id': '106169', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+08_+09', 'plan_x': '-706.770000000', 'plan_z': '2723.180000000', 'game_x': '2127.229980469', 'game_y': '0.719279945', 'game_z': '2505.179931641', 'angle_rad': '0.353952760', 'sx': '0.693333356', 'sy': '1.137784362', 'sz': '0.952586214', 'threshold_x': '2125.539488373', 'threshold_z': '2509.754832764', 'outward_x': '-0.346608234', 'outward_z': '0.938009985', 'shell_width': '11.537067036', 'shell_depth': '9.754482828', 'ground_storey_height': '4.085783643', 'upper_storey_height': '3.538509365', 'storeys': '3', 'door_width': '1.566933384', 'door_height': '3.119804720', 'door_local_x': '0.000000000', 'door_local_z': '4.877241414', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=113
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
