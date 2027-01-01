"""E09974 — Maison-atelier des petites caisses de linge de toilette ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E09974', 'entrance_id': '109974', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+12', 'plan_x': '-1883.840000000', 'plan_z': '3350.570000000', 'game_x': '950.159973145', 'game_y': '-0.059999999', 'game_z': '3132.570068359', 'angle_rad': '2.587625130', 'sx': '0.992777767', 'sy': '0.995348632', 'sz': '1.068103442', 'threshold_x': '947.283084106', 'threshold_z': '3127.919253845', 'outward_x': '-0.526065517', 'outward_z': '-0.850444044', 'shell_width': '16.519822047', 'shell_depth': '10.937379244', 'ground_storey_height': '4.012250337', 'upper_storey_height': '3.095534247', 'storeys': '2', 'door_width': '2.243677754', 'door_height': '2.729245950', 'door_local_x': '0.000000000', 'door_local_z': '5.468689622', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=388
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
