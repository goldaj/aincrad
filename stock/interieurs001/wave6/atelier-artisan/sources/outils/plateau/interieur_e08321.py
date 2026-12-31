"""E08321 — Boîtes à boucles de ceinture ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E08321', 'entrance_id': '108321', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+19_+11', 'plan_x': '2092.770000000', 'plan_z': '3101.570000000', 'game_x': '4926.770019531', 'game_y': '0.250000000', 'game_z': '2883.570068359', 'angle_rad': '2.666688570', 'sx': '1.378888857', 'sy': '0.963660300', 'sz': '0.918965488', 'threshold_x': '4924.618596191', 'threshold_z': '2879.385647888', 'outward_x': '-0.457253148', 'outward_z': '-0.889336584', 'shell_width': '22.944710587', 'shell_depth': '9.410206601', 'ground_storey_height': '3.601198540', 'upper_storey_height': '2.996983532', 'storeys': '3', 'door_width': '3.116288818', 'door_height': '2.642356542', 'door_local_x': '0.000000000', 'door_local_z': '4.705103300', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=285
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
