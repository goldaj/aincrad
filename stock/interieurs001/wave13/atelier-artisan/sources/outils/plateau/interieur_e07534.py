"""E07534 — Atelier des coussins en galet ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E07534', 'entrance_id': '107534', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+10', 'plan_x': '-2172.680000000', 'plan_z': '2954.120000000', 'game_x': '661.320007324', 'game_y': '0.425519973', 'game_z': '2736.120117188', 'angle_rad': '-3.116110847', 'sx': '0.831111118', 'sy': '0.981173098', 'sz': '1.049137965', 'threshold_x': '661.456870232', 'threshold_z': '2730.750274658', 'outward_x': '0.025479049', 'outward_z': '-0.999675356', 'shell_width': '13.829689001', 'shell_depth': '10.743172761', 'ground_storey_height': '3.955108758', 'upper_storey_height': '3.051448335', 'storeys': '2', 'door_width': '1.878311126', 'door_height': '2.690376635', 'door_local_x': '0.000000000', 'door_local_z': '5.371586381', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=186
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
