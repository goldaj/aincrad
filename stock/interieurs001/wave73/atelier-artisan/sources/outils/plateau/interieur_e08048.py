"""E08048 — Maison-atelier de pots à deux tiges et trois feuilles rondes ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E08048', 'entrance_id': '108048', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+11', 'plan_x': '-1250.940000000', 'plan_z': '3051.990000000', 'game_x': '1583.060058594', 'game_y': '0.310000002', 'game_z': '2833.989990234', 'angle_rad': '3.058340448', 'sx': '1.315555534', 'sy': '1.020975709', 'sz': '1.019827569', 'threshold_x': '1582.625857735', 'threshold_z': '2828.786557617', 'outward_x': '-0.083156070', 'outward_z': '-0.996536536', 'shell_width': '21.890844085', 'shell_depth': '10.443034308', 'ground_storey_height': '3.666323771', 'upper_storey_height': '3.175234455', 'storeys': '3', 'door_width': '2.973155507', 'door_height': '2.799515394', 'door_local_x': '0.000000000', 'door_local_z': '5.221517154', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=270
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
