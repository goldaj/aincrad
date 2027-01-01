"""E05016 — Maison-atelier de montage de petites tables à pied central ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E05016', 'entrance_id': '105016', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+09', 'plan_x': '1338.950000000', 'plan_z': '2537.000000000', 'game_x': '4172.950195312', 'game_y': '0.939999998', 'game_z': '2319.000000000', 'angle_rad': '-0.085870204', 'sx': '0.885555529', 'sy': '1.094448566', 'sz': '0.953448255', 'threshold_x': '4173.368869057', 'threshold_z': '2323.863668213', 'outward_x': '0.085764713', 'outward_z': '0.996315419', 'shell_width': '14.735644009', 'shell_depth': '9.763310133', 'ground_storey_height': '3.930164802', 'upper_storey_height': '3.403735042', 'storeys': '3', 'door_width': '2.001355496', 'door_height': '3.000977969', 'door_local_x': '0.000000000', 'door_local_z': '4.881655067', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=69
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
