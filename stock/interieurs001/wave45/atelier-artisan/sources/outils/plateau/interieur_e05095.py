"""E05095 — Maison-atelier de montage de petits repose-livres à montants étagés ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E05095', 'entrance_id': '105095', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+09', 'plan_x': '-618.250000000', 'plan_z': '2549.090000000', 'game_x': '2215.750000000', 'game_y': '0.930000007', 'game_z': '2331.090087891', 'angle_rad': '-2.497042536', 'sx': '0.986111111', 'sy': '1.041400075', 'sz': '0.971551702', 'threshold_x': '2218.738779602', 'threshold_z': '2327.113745117', 'outward_x': '0.600838876', 'outward_z': '-0.799370155', 'shell_width': '16.408888881', 'shell_depth': '9.948689434', 'ground_storey_height': '3.739667669', 'upper_storey_height': '3.238754233', 'storeys': '3', 'door_width': '2.228611110', 'door_height': '2.855519006', 'door_local_x': '0.000000000', 'door_local_z': '4.974344717', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=51
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
