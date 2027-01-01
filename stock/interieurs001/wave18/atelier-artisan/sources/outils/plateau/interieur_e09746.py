"""E09746 — Atelier des supports de brosses à double rang ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E09746', 'entrance_id': '109746', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+03_+12', 'plan_x': '-1906.990000000', 'plan_z': '3315.040000000', 'game_x': '927.010009766', 'game_y': '-0.018159999', 'game_z': '3097.040039062', 'angle_rad': '2.638414239', 'sx': '0.790555561', 'sy': '1.037966609', 'sz': '0.876724117', 'threshold_x': '924.845441284', 'threshold_z': '3093.107582397', 'outward_x': '-0.482212434', 'outward_z': '-0.876054318', 'shell_width': '13.154844542', 'shell_depth': '8.977654957', 'ground_storey_height': '4.184043401', 'upper_storey_height': '3.228076154', 'storeys': '2', 'door_width': '1.786655569', 'door_height': '2.846104442', 'door_local_x': '0.000000000', 'door_local_z': '4.488827479', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=343
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
