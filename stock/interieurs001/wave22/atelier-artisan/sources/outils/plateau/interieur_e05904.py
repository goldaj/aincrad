"""E05904 — Maison-atelier des réparateurs de charnières domestiques ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E05904', 'entrance_id': '105904', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+09', 'plan_x': '-2198.960000000', 'plan_z': '2679.360000000', 'game_x': '635.039978027', 'game_y': '0.769999981', 'game_z': '2461.360107422', 'angle_rad': '-2.757620202', 'sx': '0.927222200', 'sy': '1.107939243', 'sz': '0.977586233', 'threshold_x': '636.914974518', 'threshold_z': '2456.719328308', 'outward_x': '0.374606609', 'outward_z': '-0.927183848', 'shell_width': '15.428977416', 'shell_depth': '10.010483030', 'ground_storey_height': '3.978609823', 'upper_storey_height': '3.445691047', 'storeys': '3', 'door_width': '2.095522173', 'door_height': '3.037969405', 'door_local_x': '0.000000000', 'door_local_z': '5.005241515', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=128
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
