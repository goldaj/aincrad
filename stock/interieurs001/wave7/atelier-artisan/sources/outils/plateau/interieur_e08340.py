"""E08340 — Boîtes à petits bijoux personnels ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E08340', 'entrance_id': '108340', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+11', 'plan_x': '-295.200000000', 'plan_z': '3104.380000000', 'game_x': '2538.800048828', 'game_y': '0.244479999', 'game_z': '2886.379882812', 'angle_rad': '0.328296413', 'sx': '0.973888910', 'sy': '1.015801787', 'sz': '1.099137928', 'threshold_x': '2536.985541077', 'threshold_z': '2891.706916504', 'outward_x': '-0.322430894', 'outward_z': '0.946593006', 'shell_width': '16.205511460', 'shell_depth': '11.255172381', 'ground_storey_height': '4.094697005', 'upper_storey_height': '3.159143559', 'storeys': '2', 'door_width': '2.200988936', 'door_height': '2.785328501', 'door_local_x': '0.000000000', 'door_local_z': '5.627586190', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=293
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
