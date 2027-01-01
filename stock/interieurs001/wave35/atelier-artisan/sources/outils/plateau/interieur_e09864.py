"""E09864 — Maison-atelier de montage des petites boîtes de couture à étagère ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E09864', 'entrance_id': '109864', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+12', 'plan_x': '2364.560000000', 'plan_z': '3333.070000000', 'game_x': '5198.560058594', 'game_y': '-0.040279999', 'game_z': '3115.070068359', 'angle_rad': '2.738247042', 'sx': '0.822777760', 'sy': '1.142658949', 'sz': '0.911206902', 'threshold_x': '5196.728908234', 'threshold_z': '3110.779071655', 'outward_x': '-0.392497669', 'outward_z': '-0.919752999', 'shell_width': '13.691021920', 'shell_depth': '9.330758674', 'ground_storey_height': '4.103288285', 'upper_storey_height': '3.553669331', 'storeys': '3', 'door_width': '1.859477737', 'door_height': '3.133170838', 'door_local_x': '0.000000000', 'door_local_z': '4.665379337', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=364
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
