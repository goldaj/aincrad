"""E09208 — Atelier des trousses à outils cousues ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E09208', 'entrance_id': '109208', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+19_+11', 'plan_x': '2195.680000000', 'plan_z': '3237.270000000', 'game_x': '5029.680175781', 'game_y': '0.072920002', 'game_z': '3019.270019531', 'angle_rad': '-0.440172054', 'sx': '0.981666647', 'sy': '1.039865732', 'sz': '0.933620670', 'threshold_x': '5031.716969147', 'threshold_z': '3023.594506836', 'outward_x': '0.426095125', 'outward_z': '0.904678365', 'shell_width': '16.334933011', 'shell_depth': '9.560275658', 'ground_storey_height': '3.885978241', 'upper_storey_height': '3.233982427', 'storeys': '3', 'door_width': '2.218566623', 'door_height': '2.851311838', 'door_local_x': '0.000000000', 'door_local_z': '4.780137829', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=332
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
