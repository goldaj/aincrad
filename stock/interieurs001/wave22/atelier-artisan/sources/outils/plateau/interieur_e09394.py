"""E09394 — Maison-atelier des artisans de médaillons à feuilles rayonnantes ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E09394', 'entrance_id': '109394', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+11', 'plan_x': '2510.830000000', 'plan_z': '3263.930000000', 'game_x': '5344.830078125', 'game_y': '0.046279997', 'game_z': '3045.929931641', 'angle_rad': '0.593761051', 'sx': '1.213333295', 'sy': '1.075857639', 'sz': '1.231896494', 'threshold_x': '5341.301250000', 'threshold_z': '3051.157697144', 'outward_x': '-0.559482291', 'outward_z': '0.828842305', 'shell_width': '20.189866025', 'shell_depth': '12.614620104', 'ground_storey_height': '4.119458901', 'upper_storey_height': '3.345917258', 'storeys': '2', 'door_width': '2.742133246', 'door_height': '2.950001647', 'door_local_x': '0.000000000', 'door_local_z': '6.307310052', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=357
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
