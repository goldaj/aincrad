"""E05719 — Maison-atelier de cruchons à panse polygonale et col à deux renflements ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E05719', 'entrance_id': '105719', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+08_+09', 'plan_x': '-703.970000000', 'plan_z': '2649.260000000', 'game_x': '2130.030029297', 'game_y': '0.810000002', 'game_z': '2431.260009766', 'angle_rad': '0.386066832', 'sx': '0.839999998', 'sy': '1.083125114', 'sz': '0.852586183', 'threshold_x': '2128.386307831', 'threshold_z': '2435.303957214', 'outward_x': '-0.376547661', 'outward_z': '0.926397247', 'shell_width': '13.977599960', 'shell_depth': '8.730482513', 'ground_storey_height': '3.889502286', 'upper_storey_height': '3.368519106', 'storeys': '3', 'door_width': '1.898399995', 'door_height': '2.969929064', 'door_local_x': '0.000000000', 'door_local_z': '4.365241256', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=159
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
