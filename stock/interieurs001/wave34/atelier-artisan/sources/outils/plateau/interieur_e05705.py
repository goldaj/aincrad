"""E05705 — Maison-atelier de montage des petits anneaux de heurtoir décoratifs ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E05705', 'entrance_id': '105705', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+09', 'plan_x': '628.310000000', 'plan_z': '2647.110000000', 'game_x': '3462.310058594', 'game_y': '0.810000002', 'game_z': '2429.110107422', 'angle_rad': '0.745604641', 'sx': '0.800555578', 'sy': '1.026203513', 'sz': '1.184482745', 'threshold_x': '3458.195768738', 'threshold_z': '2433.565599060', 'outward_x': '-0.678416151', 'outward_z': '0.734677838', 'shell_width': '13.321244824', 'shell_depth': '12.129103307', 'ground_storey_height': '4.136626361', 'upper_storey_height': '3.191492926', 'storeys': '2', 'door_width': '1.809255607', 'door_height': '2.813850033', 'door_local_x': '0.000000000', 'door_local_z': '6.064551653', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=112
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
