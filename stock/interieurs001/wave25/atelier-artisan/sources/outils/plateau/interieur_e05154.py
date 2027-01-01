"""E05154 — Maison-atelier de assemblage des petits cadres à traverse centrale ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E05154', 'entrance_id': '105154', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+17_+09', 'plan_x': '1733.330000000', 'plan_z': '2558.420000000', 'game_x': '4567.330078125', 'game_y': '0.919999957', 'game_z': '2340.419921875', 'angle_rad': '0.294611582', 'sx': '1.028333306', 'sy': '1.024508476', 'sz': '0.890517245', 'threshold_x': '4566.006159363', 'threshold_z': '2344.782926331', 'outward_x': '-0.290368189', 'outward_z': '0.956914999', 'shell_width': '17.111466215', 'shell_depth': '9.118896593', 'ground_storey_height': '4.129793668', 'upper_storey_height': '3.186221361', 'storeys': '2', 'door_width': '2.324033272', 'door_height': '2.809202242', 'door_local_x': '0.000000000', 'door_local_z': '4.559448296', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=13
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
