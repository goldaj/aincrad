"""E09689 — Maison-atelier de montage de petites boîtes de brosses avec tiroir ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E09689', 'entrance_id': '109689', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+01_+12', 'plan_x': '-2482.320000000', 'plan_z': '3305.940000000', 'game_x': '351.679992676', 'game_y': '-0.010000000', 'game_z': '3087.939941406', 'angle_rad': '-2.860071058', 'sx': '1.032777791', 'sy': '0.954446614', 'sz': '1.212931054', 'threshold_x': '353.405298004', 'threshold_z': '3081.974206543', 'outward_x': '0.277817666', 'outward_z': '-0.960633824', 'shell_width': '17.185422444', 'shell_depth': '12.420413992', 'ground_storey_height': '3.847374300', 'upper_storey_height': '2.968328969', 'storeys': '2', 'door_width': '2.334077808', 'door_height': '2.617092615', 'door_local_x': '0.000000000', 'door_local_z': '6.210206996', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=383
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
