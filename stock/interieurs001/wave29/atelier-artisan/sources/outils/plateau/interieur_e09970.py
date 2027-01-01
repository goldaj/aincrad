"""E09970 — Maison-atelier de montage des plateaux de boisson avec cuillère ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E09970', 'entrance_id': '109970', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+12', 'plan_x': '-2305.550000000', 'plan_z': '3350.250000000', 'game_x': '528.450012207', 'game_y': '-0.059999999', 'game_z': '3132.250000000', 'angle_rad': '-2.856056799', 'sx': '1.396666699', 'sy': '1.036841512', 'sz': '1.243103397', 'threshold_x': '530.242764893', 'threshold_z': '3126.143011475', 'outward_x': '0.281671650', 'outward_z': '-0.959510855', 'shell_width': '23.240533865', 'shell_depth': '12.729378782', 'ground_storey_height': '3.874676729', 'upper_storey_height': '3.224577101', 'storeys': '3', 'door_width': '3.156466739', 'door_height': '2.843019425', 'door_local_x': '0.000000000', 'door_local_z': '6.364689391', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=395
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
