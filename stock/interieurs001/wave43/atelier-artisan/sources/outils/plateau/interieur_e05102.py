"""E05102 — Maison-atelier de montage de petits lutrins de cuisine à appui incliné ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E05102', 'entrance_id': '105102', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+09', 'plan_x': '-651.870000000', 'plan_z': '2550.250000000', 'game_x': '2182.129882812', 'game_y': '0.930000007', 'game_z': '2332.250000000', 'angle_rad': '0.682947297', 'sx': '0.706111124', 'sy': '0.962068021', 'sz': '0.900000019', 'threshold_x': '2179.221856689', 'threshold_z': '2335.824499817', 'outward_x': '-0.631082027', 'outward_z': '0.775716104', 'shell_width': '11.749689110', 'shell_depth': '9.216000190', 'ground_storey_height': '3.595248196', 'upper_storey_height': '2.992031546', 'storeys': '3', 'door_width': '1.595811141', 'door_height': '2.637990514', 'door_local_x': '0.000000000', 'door_local_z': '4.608000095', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=58
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
