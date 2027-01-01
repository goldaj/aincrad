"""E09834 — Maison-atelier de montage des plateaux à gobelet intégré ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E09834', 'entrance_id': '109834', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+12', 'plan_x': '-1843.370000000', 'plan_z': '3327.550000000', 'game_x': '990.630004883', 'game_y': '-0.038199998', 'game_z': '3109.550048828', 'angle_rad': '-0.458672547', 'sx': '0.983333320', 'sy': '1.126115918', 'sz': '1.004310325', 'threshold_x': '992.906698303', 'threshold_z': '3114.160638733', 'outward_x': '0.442758249', 'outward_z': '0.896641028', 'shell_width': '16.362666448', 'shell_depth': '10.284137728', 'ground_storey_height': '4.043882262', 'upper_storey_height': '3.502220505', 'storeys': '3', 'door_width': '2.222333304', 'door_height': '3.087809848', 'door_local_x': '0.000000000', 'door_local_z': '5.142068864', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=356
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
