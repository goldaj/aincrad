"""E08614 — Atelier des ustensiles pour épices ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E08614', 'entrance_id': '108614', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+11', 'plan_x': '-1678.540000000', 'plan_z': '3148.610000000', 'game_x': '1155.459960938', 'game_y': '0.189999998', 'game_z': '2930.610107422', 'angle_rad': '-2.447126157', 'sx': '1.292777756', 'sy': '1.022029161', 'sz': '1.113793073', 'threshold_x': '1159.109498901', 'threshold_z': '2926.228240967', 'outward_x': '0.639975589', 'outward_z': '-0.768395240', 'shell_width': '21.511821857', 'shell_depth': '11.405241072', 'ground_storey_height': '4.119799550', 'upper_storey_height': '3.178510692', 'storeys': '2', 'door_width': '2.921677728', 'door_height': '2.802403961', 'door_local_x': '0.000000000', 'door_local_z': '5.702620536', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=298
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
