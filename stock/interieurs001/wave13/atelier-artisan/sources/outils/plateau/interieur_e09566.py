"""E09566 — Atelier des poignées de bagages cousues ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E09566', 'entrance_id': '109566', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+11', 'plan_x': '826.820000000', 'plan_z': '3286.610000000', 'game_x': '3660.820068359', 'game_y': '0.010000000', 'game_z': '3068.610107422', 'angle_rad': '-0.573864258', 'sx': '0.785555568', 'sy': '1.055658698', 'sz': '1.210344832', 'threshold_x': '3664.184285278', 'threshold_z': '3073.814377441', 'outward_x': '0.542881334', 'outward_z': '0.839809417', 'shell_width': '13.071644655', 'shell_depth': '12.393931082', 'ground_storey_height': '3.944996555', 'upper_storey_height': '3.283098551', 'storeys': '3', 'door_width': '1.775355584', 'door_height': '2.894616150', 'door_local_x': '0.000000000', 'door_local_z': '6.196965541', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=313
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
