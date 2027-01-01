"""E08122 — Maison-atelier de pains ovales à spirale courte ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E08122', 'entrance_id': '108122', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+11', 'plan_x': '-1815.470000000', 'plan_z': '3064.940000000', 'game_x': '1018.530029297', 'game_y': '0.292239994', 'game_z': '2846.939941406', 'angle_rad': '0.681376528', 'sx': '1.324444453', 'sy': '0.962825537', 'sz': '0.998275833', 'threshold_x': '1015.310692139', 'threshold_z': '2850.909821777', 'outward_x': '-0.629862779', 'outward_z': '0.776706431', 'shell_width': '22.038755698', 'shell_depth': '10.222344525', 'ground_storey_height': '3.686658980', 'upper_storey_height': '2.994387419', 'storeys': '2', 'door_width': '2.993244464', 'door_height': '2.640067622', 'door_local_x': '0.000000000', 'door_local_z': '5.111172263', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=269
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
