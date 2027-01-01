"""E09944 — Maison-atelier de montage des petits supports de linge et peigne ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E09944', 'entrance_id': '109944', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+12', 'plan_x': '-1831.140000000', 'plan_z': '3346.060000000', 'game_x': '1002.859985352', 'game_y': '-0.059999999', 'game_z': '3128.060058594', 'angle_rad': '2.605252988', 'sx': '0.753333342', 'sy': '1.089422107', 'sz': '1.017241379', 'threshold_x': '1000.198592529', 'threshold_z': '3123.583103638', 'outward_x': '-0.510993054', 'outward_z': '-0.859584841', 'shell_width': '12.535466804', 'shell_depth': '10.416551720', 'ground_storey_height': '4.071170413', 'upper_storey_height': '3.388102752', 'storeys': '3', 'door_width': '1.702533352', 'door_height': '2.987195417', 'door_local_x': '0.000000000', 'door_local_z': '5.208275860', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=358
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
