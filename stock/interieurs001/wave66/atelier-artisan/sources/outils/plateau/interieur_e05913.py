"""E05913 — Maison-atelier de supports pour coupelles suspendues ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E05913', 'entrance_id': '105913', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+09', 'plan_x': '-1822.780000000', 'plan_z': '2681.300000000', 'game_x': '1011.219970703', 'game_y': '0.769999981', 'game_z': '2463.300048828', 'angle_rad': '0.677711378', 'sx': '0.886111116', 'sy': '0.957038105', 'sz': '1.038793111', 'threshold_x': '1007.885132751', 'threshold_z': '2467.443306274', 'outward_x': '-0.627011809', 'outward_z': '0.779009751', 'shell_width': '14.744888964', 'shell_depth': '10.637241453', 'ground_storey_height': '3.576451397', 'upper_storey_height': '2.976388505', 'storeys': '3', 'door_width': '2.002611121', 'door_height': '2.624198483', 'door_local_x': '0.000000000', 'door_local_z': '5.318620726', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=126
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
