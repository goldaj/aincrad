"""E09862 — Maison-atelier de plateaux de collation à coupe et fruits ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E09862', 'entrance_id': '109862', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+12', 'plan_x': '1379.310000000', 'plan_z': '3332.970000000', 'game_x': '4213.310058594', 'game_y': '-0.039999999', 'game_z': '3114.969970703', 'angle_rad': '0.284663202', 'sx': '0.837777770', 'sy': '1.016475677', 'sz': '0.879310337', 'threshold_x': '4212.045723572', 'threshold_z': '3119.290859680', 'outward_x': '-0.280834223', 'outward_z': '0.959756292', 'shell_width': '13.940622094', 'shell_depth': '9.004137849', 'ground_storey_height': '3.650164158', 'upper_storey_height': '3.161239357', 'storeys': '3', 'door_width': '1.893377760', 'door_height': '2.787176308', 'door_local_x': '0.000000000', 'door_local_z': '4.502068924', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=373
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
