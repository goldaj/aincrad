"""E09978 — Maison-atelier de menuiserie des petits plateaux à bord haut ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E09978', 'entrance_id': '109978', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+12', 'plan_x': '839.890000000', 'plan_z': '3350.960000000', 'game_x': '3673.889892578', 'game_y': '-0.059999999', 'game_z': '3132.959960938', 'angle_rad': '2.540501276', 'sx': '0.699444453', 'sy': '1.004223228', 'sz': '1.089655162', 'threshold_x': '3670.734709167', 'threshold_z': '3128.358825989', 'outward_x': '-0.565542890', 'outward_z': '-0.824718885', 'shell_width': '11.638755705', 'shell_depth': '11.158068860', 'ground_storey_height': '3.845170738', 'upper_storey_height': '3.123134238', 'storeys': '2', 'door_width': '1.580744465', 'door_height': '2.753580090', 'door_local_x': '0.000000000', 'door_local_z': '5.579034430', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=403
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
