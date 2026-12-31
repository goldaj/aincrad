"""E09519 — Horlogettes de chevet ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E09519', 'entrance_id': '109519', 'model': 'Rue0', 'bank': 'ville', 'role_hint': 'Cadran', 'roof': 'ardoise', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+09_+11', 'plan_x': '-435.540000000', 'plan_z': '3281.060000000', 'game_x': '2398.459960938', 'game_y': '0.020000000', 'game_z': '3063.060058594', 'angle_rad': '0.336674019', 'sx': '1.293888855', 'sy': '1.052646756', 'sz': '0.847413820', 'threshold_x': '2397.026653442', 'threshold_z': '3067.155233459', 'outward_x': '-0.330349670', 'outward_z': '0.943858621', 'shell_width': '21.530310546', 'shell_depth': '8.677517515', 'ground_storey_height': '4.189534090', 'upper_storey_height': '3.273731412', 'storeys': '2', 'door_width': '2.404045492', 'door_height': '2.809514192', 'door_local_x': '0.000000000', 'door_local_z': '4.338758758', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=299
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
