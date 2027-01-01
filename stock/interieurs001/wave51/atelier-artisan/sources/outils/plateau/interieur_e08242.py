"""E08242 — Maison-atelier de tartelettes à couronne et deux quartiers ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E08242', 'entrance_id': '108242', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+14_+11', 'plan_x': '995.910000000', 'plan_z': '3086.500000000', 'game_x': '3829.909912109', 'game_y': '0.259999990', 'game_z': '2868.500000000', 'angle_rad': '2.583785433', 'sx': '1.287777770', 'sy': '1.019060850', 'sz': '1.056896540', 'threshold_x': '3827.045559082', 'threshold_z': '2863.908947754', 'outward_x': '-0.529327079', 'outward_z': '-0.848417847', 'shell_width': '21.428622085', 'shell_depth': '10.822620568', 'ground_storey_height': '3.901983995', 'upper_storey_height': '3.169279244', 'storeys': '2', 'door_width': '2.910377759', 'door_height': '2.794264851', 'door_local_x': '0.000000000', 'door_local_z': '5.411310284', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=303
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
