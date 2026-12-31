"""E07341 — Atelier des godets à semis compartimentés ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E07341', 'entrance_id': '107341', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+12_+10', 'plan_x': '313.740000000', 'plan_z': '2922.230000000', 'game_x': '3147.739990234', 'game_y': '0.469999999', 'game_z': '2704.229980469', 'angle_rad': '2.652900470', 'sx': '1.177777756', 'sy': '0.966000676', 'sz': '0.947413803', 'threshold_x': '3145.462696991', 'threshold_z': '2699.947014771', 'outward_x': '-0.469471557', 'outward_z': '-0.882947596', 'shell_width': '19.598221861', 'shell_depth': '9.701517343', 'ground_storey_height': '3.609944527', 'upper_storey_height': '3.004262103', 'storeys': '3', 'door_width': '2.661777729', 'door_height': '2.648773854', 'door_local_x': '0.000000000', 'door_local_z': '4.850758671', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=253
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
