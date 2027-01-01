"""E05002 — Maison-atelier de réparation des petits porte-livres ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E05002', 'entrance_id': '105002', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+12_+09', 'plan_x': '493.330000000', 'plan_z': '2535.040000000', 'game_x': '3327.330078125', 'game_y': '0.941839993', 'game_z': '2317.040039062', 'angle_rad': '0.647691705', 'sx': '0.716666667', 'sy': '0.953482926', 'sz': '1.142241374', 'threshold_x': '3323.801537476', 'threshold_z': '2321.703914185', 'outward_x': '-0.603347199', 'outward_z': '0.797478625', 'shell_width': '11.925333341', 'shell_depth': '11.696551675', 'ground_storey_height': '3.423957187', 'upper_storey_height': '2.965331900', 'storeys': '3', 'door_width': '1.619666668', 'door_height': '2.614450183', 'door_local_x': '0.000000000', 'door_local_z': '5.848275837', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=55
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
