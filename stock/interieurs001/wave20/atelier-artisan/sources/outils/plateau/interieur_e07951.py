"""E07951 — Atelier des supports de trois petits pots suspendus ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E07951', 'entrance_id': '107951', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+10', 'plan_x': '914.620000000', 'plan_z': '3033.050000000', 'game_x': '3748.620117188', 'game_y': '0.329799980', 'game_z': '2815.050048828', 'angle_rad': '-0.139277268', 'sx': '0.926111140', 'sy': '1.095211506', 'sz': '1.121551754', 'threshold_x': '3749.417312088', 'threshold_z': '2820.736788330', 'outward_x': '0.138827418', 'outward_z': '0.990316590', 'shell_width': '15.410489364', 'shell_depth': '11.484689961', 'ground_storey_height': '4.092805398', 'upper_storey_height': '3.406107783', 'storeys': '3', 'door_width': '2.093011176', 'door_height': '3.003069949', 'door_local_x': '0.000000000', 'door_local_z': '5.742344980', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=281
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
