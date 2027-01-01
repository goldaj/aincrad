"""E05514 — Maison-atelier de glaçage de vases à panse et col évasé ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E05514', 'entrance_id': '105514', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+13_+09', 'plan_x': '619.500000000', 'plan_z': '2615.910000000', 'game_x': '3453.500000000', 'game_y': '0.848359942', 'game_z': '2397.909912109', 'angle_rad': '0.727278696', 'sx': '0.845555559', 'sy': '1.026634216', 'sz': '0.855172427', 'threshold_x': '3450.589012451', 'threshold_z': '2401.180579224', 'outward_x': '-0.664839322', 'outward_z': '0.746986396', 'shell_width': '14.070044503', 'shell_depth': '8.756965658', 'ground_storey_height': '3.836532066', 'upper_storey_height': '3.192832413', 'storeys': '3', 'door_width': '1.910955563', 'door_height': '2.815031021', 'door_local_x': '0.000000000', 'door_local_z': '4.378482829', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=148
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
