"""E05306 — Maison-atelier de glaçage de vases à panse aplatie ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E05306', 'entrance_id': '105306', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+09', 'plan_x': '1438.800000000', 'plan_z': '2582.550000000', 'game_x': '4272.799804688', 'game_y': '0.889999986', 'game_z': '2364.550048828', 'angle_rad': '-0.117460659', 'sx': '0.897777754', 'sy': '1.081964135', 'sz': '0.965517240', 'threshold_x': '4273.379131050', 'threshold_z': '2369.459433899', 'outward_x': '0.117190744', 'outward_z': '0.993109425', 'shell_width': '14.939021828', 'shell_depth': '9.886896542', 'ground_storey_height': '4.043299973', 'upper_storey_height': '3.364908460', 'storeys': '3', 'door_width': '2.028977724', 'door_height': '2.966745659', 'door_local_x': '0.000000000', 'door_local_z': '4.943448271', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=134
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
