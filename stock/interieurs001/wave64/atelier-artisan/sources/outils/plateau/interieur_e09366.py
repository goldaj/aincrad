"""E09366 — Maison-atelier de porte-linges à barre et double pied de renfort ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E09366', 'entrance_id': '109366', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+11', 'plan_x': '-551.880000000', 'plan_z': '3260.530000000', 'game_x': '2282.120117188', 'game_y': '0.049999997', 'game_z': '3042.530029297', 'angle_rad': '-2.828480579', 'sx': '0.856111091', 'sy': '1.048565865', 'sz': '1.142241331', 'threshold_x': '2283.921508331', 'threshold_z': '3036.966099243', 'outward_x': '0.308020887', 'outward_z': '-0.951379595', 'shell_width': '14.245688556', 'shell_depth': '11.696551235', 'ground_storey_height': '3.765400020', 'upper_storey_height': '3.261039839', 'storeys': '3', 'door_width': '1.934811066', 'door_height': '2.875167601', 'door_local_x': '0.000000000', 'door_local_z': '5.848275617', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=351
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
