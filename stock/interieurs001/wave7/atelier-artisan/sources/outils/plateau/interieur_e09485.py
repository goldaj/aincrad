"""E09485 — Leurres décoratifs sans hameçon ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E09485', 'entrance_id': '109485', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+11', 'plan_x': '-642.170000000', 'plan_z': '3276.290000000', 'game_x': '2191.830078125', 'game_y': '0.026839999', 'game_z': '3058.290039062', 'angle_rad': '-2.768092213', 'sx': '1.247777808', 'sy': '0.978734732', 'sz': '1.162068918', 'threshold_x': '2194.001019440', 'threshold_z': '3052.750449829', 'outward_x': '0.364876767', 'outward_z': '-0.931055823', 'shell_width': '20.763022721', 'shell_depth': '11.899585718', 'ground_storey_height': '3.945279703', 'upper_storey_height': '3.043865016', 'storeys': '2', 'door_width': '2.819977845', 'door_height': '2.683690634', 'door_local_x': '0.000000000', 'door_local_z': '5.949792859', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=373
ROLE_INDEX=31
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
