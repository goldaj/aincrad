"""E05698 — Maison-atelier de montage de petites boîtes à couvercle coulissant ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E05698', 'entrance_id': '105698', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+17_+09', 'plan_x': '1556.850000000', 'plan_z': '2646.230000000', 'game_x': '4390.850097656', 'game_y': '0.810000002', 'game_z': '2428.229980469', 'angle_rad': '0.212930164', 'sx': '1.395555603', 'sy': '1.071870923', 'sz': '1.055172393', 'threshold_x': '4389.708419113', 'threshold_z': '2433.510452881', 'outward_x': '-0.211324792', 'outward_z': '0.977415895', 'shell_width': '23.222045232', 'shell_depth': '10.804965301', 'ground_storey_height': '4.005581639', 'upper_storey_height': '3.333518571', 'storeys': '3', 'door_width': '3.153955662', 'door_height': '2.939070071', 'door_local_x': '0.000000000', 'door_local_z': '5.402482651', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=94
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
