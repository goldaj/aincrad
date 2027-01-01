"""E07196 — Maison-atelier de préparation des billets à double pli ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E07196', 'entrance_id': '107196', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+06_+10', 'plan_x': '-1098.420000000', 'plan_z': '2897.340000000', 'game_x': '1735.579956055', 'game_y': '0.500000000', 'game_z': '2679.340087891', 'angle_rad': '2.779960425', 'sx': '1.162222168', 'sy': '1.078394175', 'sz': '1.015517227', 'threshold_x': '1733.740384216', 'threshold_z': '2674.476936951', 'outward_x': '-0.353801361', 'outward_z': '-0.935320585', 'shell_width': '19.339376883', 'shell_depth': '10.398896406', 'ground_storey_height': '4.129171294', 'upper_storey_height': '3.353805883', 'storeys': '2', 'door_width': '2.626622101', 'door_height': '2.956956827', 'door_local_x': '0.000000000', 'door_local_z': '5.199448203', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=161
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
