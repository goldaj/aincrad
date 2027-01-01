"""E05569 — Maison-atelier de montage des petits tirants à deux anneaux ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E05569', 'entrance_id': '105569', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+09', 'plan_x': '-1722.770000000', 'plan_z': '2623.990000000', 'game_x': '1111.229980469', 'game_y': '0.836039960', 'game_z': '2405.989990234', 'angle_rad': '0.609643480', 'sx': '1.101666666', 'sy': '1.036991119', 'sz': '1.102586224', 'threshold_x': '1107.997655029', 'threshold_z': '2410.618253784', 'outward_x': '-0.572575203', 'outward_z': '0.819852204', 'shell_width': '18.331733329', 'shell_depth': '11.290482936', 'ground_storey_height': '3.970638996', 'upper_storey_height': '3.225042381', 'storeys': '2', 'door_width': '2.489766666', 'door_height': '2.843429649', 'door_local_x': '0.000000000', 'door_local_z': '5.645241468', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=73
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
