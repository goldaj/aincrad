"""E05599 — Maison-atelier de plaques à relief en trois demi-cercles ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E05599', 'entrance_id': '105599', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+09', 'plan_x': '1118.010000000', 'plan_z': '2629.240000000', 'game_x': '3952.010009766', 'game_y': '0.829999983', 'game_z': '2411.239990234', 'angle_rad': '-0.184830357', 'sx': '1.235555590', 'sy': '1.018886566', 'sz': '1.062068921', 'threshold_x': '3953.009366226', 'threshold_z': '2416.585163574', 'outward_x': '0.183779783', 'outward_z': '0.982967442', 'shell_width': '20.559645022', 'shell_depth': '10.875585753', 'ground_storey_height': '3.807579098', 'upper_storey_height': '3.168737221', 'storeys': '3', 'door_width': '2.792355634', 'door_height': '2.793786964', 'door_local_x': '0.000000000', 'door_local_z': '5.437792877', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=114
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
