"""E09392 — Plats de petits fromages ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E09392', 'entrance_id': '109392', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+04_+11', 'plan_x': '-1645.610000000', 'plan_z': '3263.550000000', 'game_x': '1188.390014648', 'game_y': '0.047799997', 'game_z': '3045.550048828', 'angle_rad': '-2.924124627', 'sx': '0.982777802', 'sy': '1.028203726', 'sz': '0.939655203', 'threshold_x': '1189.428033752', 'threshold_z': '3040.852329102', 'outward_x': '0.215757980', 'outward_z': '-0.976446872', 'shell_width': '16.353422620', 'shell_depth': '9.622069276', 'ground_storey_height': '3.842397323', 'upper_storey_height': '3.197713587', 'storeys': '3', 'door_width': '2.221077832', 'door_height': '2.819334616', 'door_local_x': '0.000000000', 'door_local_z': '4.811034638', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=366
ROLE_INDEX=30
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
