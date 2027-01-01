"""E05031 — Maison-atelier de montage de petits bancs à deux traverses hautes ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E05031', 'entrance_id': '105031', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+06_+09', 'plan_x': '-1123.300000000', 'plan_z': '2540.060000000', 'game_x': '1710.699951172', 'game_y': '0.939999998', 'game_z': '2322.060058594', 'angle_rad': '-0.649960601', 'sx': '1.074999992', 'sy': '1.020987034', 'sz': '1.193965489', 'threshold_x': '1714.399326477', 'threshold_z': '2326.926746826', 'outward_x': '0.605155040', 'outward_z': '0.796107642', 'shell_width': '17.887999866', 'shell_depth': '12.226206607', 'ground_storey_height': '3.815428545', 'upper_storey_height': '3.175269675', 'storeys': '3', 'door_width': '2.429499982', 'door_height': '2.799546447', 'door_local_x': '0.000000000', 'door_local_z': '6.113103304', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=84
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
