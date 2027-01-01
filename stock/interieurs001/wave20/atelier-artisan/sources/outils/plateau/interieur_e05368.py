"""E05368 — Atelier des tablettes de service à deux poignées ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E05368', 'entrance_id': '105368', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+09', 'plan_x': '1248.870000000', 'plan_z': '2591.950000000', 'game_x': '4082.870117188', 'game_y': '0.879999995', 'game_z': '2373.949951172', 'angle_rad': '2.965838014', 'sx': '0.768333361', 'sy': '0.976370811', 'sz': '0.873275860', 'threshold_x': '4082.088327255', 'threshold_z': '2369.547657776', 'outward_x': '-0.174851202', 'outward_z': '-0.984594870', 'shell_width': '12.785067122', 'shell_depth': '8.942344803', 'ground_storey_height': '3.935750741', 'upper_storey_height': '3.036513224', 'storeys': '2', 'door_width': '1.736433395', 'door_height': '2.677208765', 'door_local_x': '0.000000000', 'door_local_z': '4.471172401', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=55
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
