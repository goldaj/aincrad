"""E08289 — Poterie des anses ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E08289', 'entrance_id': '108289', 'model': 'Rue3', 'bank': 'ville', 'role_hint': 'Poterie', 'roof': 'pale', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+17_+11', 'plan_x': '1671.950000000', 'plan_z': '3095.980000000', 'game_x': '4505.950195312', 'game_y': '0.250000000', 'game_z': '2877.979980469', 'angle_rad': '-2.721491885', 'sx': '0.863333324', 'sy': '1.043846607', 'sz': '0.876724137', 'threshold_x': '4507.780974579', 'threshold_z': '2873.881466064', 'outward_x': '0.407852461', 'outward_z': '-0.913047846', 'shell_width': '14.365866511', 'shell_depth': '8.977655160', 'ground_storey_height': '4.024028671', 'upper_storey_height': '3.246362948', 'storeys': '3', 'door_width': '1.604073316', 'door_height': '2.786026595', 'door_local_x': '0.000000000', 'door_local_z': '4.488827580', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=242
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
