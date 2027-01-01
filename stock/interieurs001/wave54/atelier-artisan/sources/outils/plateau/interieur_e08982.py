"""E08982 — Maison-atelier de maquettes de petits porches à quatre piliers ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E08982', 'entrance_id': '108982', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+21_+11', 'plan_x': '2550.480000000', 'plan_z': '3205.030000000', 'game_x': '5384.479980469', 'game_y': '0.111879997', 'game_z': '2987.030029297', 'angle_rad': '0.672649905', 'sx': '1.233888876', 'sy': '1.079206109', 'sz': '0.958620702', 'threshold_x': '5381.421911926', 'threshold_z': '2990.869044189', 'outward_x': '-0.623060857', 'outward_z': '0.782173362', 'shell_width': '20.531910901', 'shell_depth': '9.816275986', 'ground_storey_height': '4.132280192', 'upper_storey_height': '3.356330999', 'storeys': '2', 'door_width': '2.788588860', 'door_height': '2.959183151', 'door_local_x': '0.000000000', 'door_local_z': '4.908137993', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=333
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
