"""E05250 — Maison-atelier de coffrets à deux cadres de façade ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E05250', 'entrance_id': '105250', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+09', 'plan_x': '-1717.670000000', 'plan_z': '2573.080000000', 'game_x': '1116.329956055', 'game_y': '0.899999976', 'game_z': '2355.080078125', 'angle_rad': '0.648215281', 'sx': '0.744444435', 'sy': '0.996915162', 'sz': '0.902586214', 'threshold_x': '1113.539813843', 'threshold_z': '2358.763959045', 'outward_x': '-0.603764657', 'outward_z': '0.797162618', 'shell_width': '12.387555394', 'shell_depth': '9.242482826', 'ground_storey_height': '3.579922345', 'upper_storey_height': '3.100406153', 'storeys': '3', 'door_width': '1.682444423', 'door_height': '2.733541373', 'door_local_x': '0.000000000', 'door_local_z': '4.621241413', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=23
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
