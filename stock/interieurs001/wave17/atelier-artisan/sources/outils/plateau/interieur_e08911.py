"""E08911 — Atelier des garnitures de sacoche à trois poches ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E08911', 'entrance_id': '108911', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+11', 'plan_x': '-2066.570000000', 'plan_z': '3193.750000000', 'game_x': '767.429992676', 'game_y': '0.129999995', 'game_z': '2975.750000000', 'angle_rad': '-0.496197085', 'sx': '1.123888875', 'sy': '0.996807694', 'sz': '0.836206885', 'threshold_x': '769.468291931', 'threshold_z': '2979.515042419', 'outward_x': '0.476084708', 'outward_z': '0.879399426', 'shell_width': '18.701510886', 'shell_depth': '8.562758498', 'ground_storey_height': '3.725070354', 'upper_storey_height': '3.100071930', 'storeys': '3', 'door_width': '2.539988858', 'door_height': '2.733246698', 'door_local_x': '0.000000000', 'door_local_z': '4.281379249', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=326
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
