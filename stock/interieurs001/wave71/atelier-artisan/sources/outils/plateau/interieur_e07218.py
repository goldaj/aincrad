"""E07218 — Maison-atelier de cahiers à couverture barrée et losange central ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E07218', 'entrance_id': '107218', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+10', 'plan_x': '-1228.710000000', 'plan_z': '2901.060000000', 'game_x': '1605.290039062', 'game_y': '0.497759998', 'game_z': '2683.060058594', 'angle_rad': '2.778564168', 'sx': '1.323333291', 'sy': '1.106523633', 'sz': '0.941379327', 'threshold_x': '1603.578472443', 'threshold_z': '2678.554327698', 'outward_x': '-0.355106964', 'outward_z': '-0.934825676', 'shell_width': '22.020265967', 'shell_depth': '9.639724312', 'ground_storey_height': '3.973526366', 'upper_storey_height': '3.441288499', 'storeys': '3', 'door_width': '2.990733238', 'door_height': '3.034087802', 'door_local_x': '0.000000000', 'door_local_z': '4.819862156', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=172
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
