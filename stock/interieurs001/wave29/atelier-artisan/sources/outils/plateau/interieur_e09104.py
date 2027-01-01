"""E09104 — Maison-atelier de finition des petites pochettes à charnière textile ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E09104', 'entrance_id': '109104', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+09_+11', 'plan_x': '-341.060000000', 'plan_z': '3222.680000000', 'game_x': '2492.939941406', 'game_y': '0.099999994', 'game_z': '3004.679931641', 'angle_rad': '0.402647460', 'sx': '1.168333365', 'sy': '1.082612753', 'sz': '0.925862057', 'threshold_x': '2491.082384491', 'threshold_z': '3009.041239319', 'outward_x': '-0.391855447', 'outward_z': '0.920026798', 'shell_width': '19.441067193', 'shell_depth': '9.480827465', 'ground_storey_height': '4.045723858', 'upper_storey_height': '3.366925662', 'storeys': '3', 'door_width': '2.640433405', 'door_height': '2.968524168', 'door_local_x': '0.000000000', 'door_local_z': '4.740413733', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=325
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
