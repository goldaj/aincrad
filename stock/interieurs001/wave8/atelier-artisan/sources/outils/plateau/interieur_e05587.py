"""E05587 — Atelier des poignées de casseroles ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E05587', 'entrance_id': '105587', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+09', 'plan_x': '-548.430000000', 'plan_z': '2627.180000000', 'game_x': '2285.570068359', 'game_y': '0.829999983', 'game_z': '2409.179931641', 'angle_rad': '0.645946359', 'sx': '1.080555534', 'sy': '1.061224461', 'sz': '0.828448251', 'threshold_x': '2283.016785431', 'threshold_z': '2412.567022400', 'outward_x': '-0.601954405', 'outward_z': '0.798530460', 'shell_width': '17.980444090', 'shell_depth': '8.483310091', 'ground_storey_height': '3.810857038', 'upper_storey_height': '3.300408072', 'storeys': '3', 'door_width': '2.442055507', 'door_height': '2.909877471', 'door_local_x': '0.000000000', 'door_local_z': '4.241655045', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=91
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
