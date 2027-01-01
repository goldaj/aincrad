"""E07146 — Maison-atelier de tressage des rubans en losange ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E07146', 'entrance_id': '107146', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+10', 'plan_x': '943.600000000', 'plan_z': '2889.170000000', 'game_x': '3777.600097656', 'game_y': '0.509999990', 'game_z': '2671.169921875', 'angle_rad': '2.951177230', 'sx': '1.213888851', 'sy': '1.093370795', 'sz': '1.137931005', 'threshold_x': '3776.497389984', 'threshold_z': '2665.449019775', 'outward_x': '-0.189266826', 'outward_z': '-0.981925694', 'shell_width': '20.199110477', 'shell_depth': '11.652413491', 'ground_storey_height': '4.186516775', 'upper_storey_height': '3.400383173', 'storeys': '2', 'door_width': '2.743388803', 'door_height': '2.998022721', 'door_local_x': '0.000000000', 'door_local_z': '5.826206746', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=175
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
