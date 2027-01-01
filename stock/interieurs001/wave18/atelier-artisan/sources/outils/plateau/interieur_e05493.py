"""E05493 — Atelier des menuisiers de plateaux à volets ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E05493', 'entrance_id': '105493', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+17_+09', 'plan_x': '1739.240000000', 'plan_z': '2612.330000000', 'game_x': '4573.240234375', 'game_y': '0.852679968', 'game_z': '2394.330078125', 'angle_rad': '-2.901260814', 'sx': '1.335555546', 'sy': '1.131208181', 'sz': '0.891379303', 'threshold_x': '4574.326547394', 'threshold_z': '2389.897385864', 'outward_x': '0.238024942', 'outward_z': '-0.971259042', 'shell_width': '22.223644291', 'shell_depth': '9.127724065', 'ground_storey_height': '4.062168579', 'upper_storey_height': '3.518057444', 'storeys': '3', 'door_width': '3.018355535', 'door_height': '3.101772833', 'door_local_x': '0.000000000', 'door_local_z': '4.563862033', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=83
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
