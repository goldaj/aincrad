"""E08775 — Maison-atelier de médaillons à trame de losanges ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E08775', 'entrance_id': '108775', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+12_+11', 'plan_x': '264.020000000', 'plan_z': '3173.810000000', 'game_x': '3098.020019531', 'game_y': '0.156759992', 'game_z': '2955.810058594', 'angle_rad': '3.116983512', 'sx': '0.693888899', 'sy': '1.090566754', 'sz': '1.032758616', 'threshold_x': '3097.889906311', 'threshold_z': '2950.523935547', 'outward_x': '-0.024606658', 'outward_z': '-0.999697210', 'shell_width': '11.546311274', 'shell_depth': '10.575448230', 'ground_storey_height': '4.175780102', 'upper_storey_height': '3.391662606', 'storeys': '2', 'door_width': '1.568188911', 'door_height': '2.990334040', 'door_local_x': '0.000000000', 'door_local_z': '5.287724115', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=309
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
