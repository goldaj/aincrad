"""E08454 — Grès des petits feux ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E08454', 'entrance_id': '108454', 'model': 'Rue3', 'bank': 'ville', 'role_hint': 'Poterie', 'roof': 'pale', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+10_+11', 'plan_x': '-245.440000000', 'plan_z': '3124.050000000', 'game_x': '2588.560058594', 'game_y': '0.215800002', 'game_z': '2906.050048828', 'angle_rad': '0.330914435', 'sx': '1.158333309', 'sy': '1.181342959', 'sz': '1.183620665', 'threshold_x': '2586.591071472', 'threshold_z': '2911.781397705', 'outward_x': '-0.324907987', 'outward_z': '0.945745632', 'shell_width': '19.274666269', 'shell_depth': '12.120275613', 'ground_storey_height': '4.554077109', 'upper_storey_height': '3.673976604', 'storeys': '3', 'door_width': '2.152183289', 'door_height': '3.153004359', 'door_local_x': '0.000000000', 'door_local_z': '6.060137807', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=246
ROLE_INDEX=32
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
