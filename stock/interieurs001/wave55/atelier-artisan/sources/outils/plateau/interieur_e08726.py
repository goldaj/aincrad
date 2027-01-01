"""E08726 — Maison-atelier de plateaux avec coupe à deux pains ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E08726', 'entrance_id': '108726', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+11', 'plan_x': '-1381.270000000', 'plan_z': '3166.550000000', 'game_x': '1452.729980469', 'game_y': '0.159999996', 'game_z': '2948.550048828', 'angle_rad': '-0.338942925', 'sx': '0.930000009', 'sy': '1.104205251', 'sz': '1.144827584', 'threshold_x': '1454.678878479', 'threshold_z': '2954.078084717', 'outward_x': '0.332490343', 'outward_z': '0.943106660', 'shell_width': '15.475200157', 'shell_depth': '11.723034461', 'ground_storey_height': '4.126415022', 'upper_storey_height': '3.434078330', 'storeys': '3', 'door_width': '2.101800021', 'door_height': '3.027730798', 'door_local_x': '0.000000000', 'door_local_z': '5.861517230', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=313
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
