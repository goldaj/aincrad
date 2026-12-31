"""E09538 — Atelier des coffrets de fleurs séchées ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E09538', 'entrance_id': '109538', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+20_+11', 'plan_x': '2500.480000000', 'plan_z': '3283.160000000', 'game_x': '5334.479980469', 'game_y': '0.019360000', 'game_z': '3065.159912109', 'angle_rad': '0.673173497', 'sx': '1.108333318', 'sy': '0.986218035', 'sz': '1.024999990', 'threshold_x': '5331.208008423', 'threshold_z': '3069.263045349', 'outward_x': '-0.623470311', 'outward_z': '0.781847025', 'shell_width': '18.442666413', 'shell_depth': '10.495999896', 'ground_storey_height': '3.541508964', 'upper_storey_height': '3.067138090', 'storeys': '3', 'door_width': '2.504833299', 'door_height': '2.704209853', 'door_local_x': '0.000000000', 'door_local_z': '5.247999948', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=318
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
