"""E05883 — Atelier des crochets pour paniers suspendus ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E05883', 'entrance_id': '105883', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+12_+09', 'plan_x': '439.350000000', 'plan_z': '2676.660000000', 'game_x': '3273.350097656', 'game_y': '0.769999981', 'game_z': '2458.659912109', 'angle_rad': '-2.406809016', 'sx': '1.059999998', 'sy': '1.112996817', 'sz': '1.106896543', 'threshold_x': '3277.149613342', 'threshold_z': '2454.454904785', 'outward_x': '0.670426635', 'outward_z': '-0.741975826', 'shell_width': '17.638399967', 'shell_depth': '11.334620602', 'ground_storey_height': '3.996771569', 'upper_storey_height': '3.461420100', 'storeys': '3', 'door_width': '2.395599996', 'door_height': '3.051837271', 'door_local_x': '0.000000000', 'door_local_z': '5.667310301', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=118
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
