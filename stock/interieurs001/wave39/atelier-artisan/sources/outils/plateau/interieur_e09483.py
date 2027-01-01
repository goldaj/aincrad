"""E09483 — Maison-atelier de montage des boîtes à linge à deux poignées ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E09483', 'entrance_id': '109483', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+20_+11', 'plan_x': '2458.130000000', 'plan_z': '3276.150000000', 'game_x': '5292.129882812', 'game_y': '0.027400000', 'game_z': '3058.149902344', 'angle_rad': '0.641233976', 'sx': '0.794444445', 'sy': '1.063573003', 'sz': '0.887068966', 'threshold_x': '5289.413051453', 'threshold_z': '3061.789505615', 'outward_x': '-0.598184754', 'outward_z': '0.801358222', 'shell_width': '13.219555565', 'shell_depth': '9.083586211', 'ground_storey_height': '4.072421028', 'upper_storey_height': '3.307712039', 'storeys': '2', 'door_width': '1.795444446', 'door_height': '2.916317174', 'door_local_x': '0.000000000', 'door_local_z': '4.541793105', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=371
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
