"""E07324 — Petits métiers à tisser portatifs ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E07324', 'entrance_id': '107324', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+12_+10', 'plan_x': '421.970000000', 'plan_z': '2919.190000000', 'game_x': '3255.969970703', 'game_y': '0.469999999', 'game_z': '2701.189941406', 'angle_rad': '-2.432814441', 'sx': '1.285000040', 'sy': '1.115898728', 'sz': '0.832758628', 'threshold_x': '3258.745257568', 'threshold_z': '2697.953102417', 'outward_x': '0.650906728', 'outward_z': '-0.759157712', 'shell_width': '21.382400668', 'shell_depth': '8.527448347', 'ground_storey_height': '4.170113548', 'upper_storey_height': '3.470445045', 'storeys': '3', 'door_width': '2.904100091', 'door_height': '3.059794313', 'door_local_x': '0.000000000', 'door_local_z': '4.263724173', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=214
ROLE_INDEX=33
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
