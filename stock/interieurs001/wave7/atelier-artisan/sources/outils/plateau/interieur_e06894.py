"""E06894 — Boîtes à boutures de table ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E06894', 'entrance_id': '106894', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+16_+10', 'plan_x': '1297.780000000', 'plan_z': '2843.570000000', 'game_x': '4131.779785156', 'game_y': '0.567719996', 'game_z': '2625.570068359', 'angle_rad': '2.961998277', 'sx': '0.832777767', 'sy': '1.006672144', 'sz': '0.906034479', 'threshold_x': '4130.951136780', 'threshold_z': '2621.005782776', 'outward_x': '-0.178630488', 'outward_z': '-0.983916231', 'shell_width': '13.857422047', 'shell_depth': '9.277793061', 'ground_storey_height': '3.761933802', 'upper_storey_height': '3.130750368', 'storeys': '3', 'door_width': '1.882077754', 'door_height': '2.760295019', 'door_local_x': '0.000000000', 'door_local_z': '4.638896530', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=106
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
