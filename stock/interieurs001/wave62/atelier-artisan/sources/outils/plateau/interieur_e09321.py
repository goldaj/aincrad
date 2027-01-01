"""E09321 — Maison-atelier de maquettes de petits porches à trois piliers ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E09321', 'entrance_id': '109321', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+11', 'plan_x': '-697.110000000', 'plan_z': '3253.590000000', 'game_x': '2136.889892578', 'game_y': '0.057639997', 'game_z': '3035.590087891', 'angle_rad': '0.402298392', 'sx': '1.037222236', 'sy': '1.030767441', 'sz': '1.264655219', 'threshold_x': '2134.354694672', 'threshold_z': '3041.548178711', 'outward_x': '-0.391534271', 'outward_z': '0.920163526', 'shell_width': '17.259377999', 'shell_depth': '12.950069444', 'ground_storey_height': '3.851977926', 'upper_storey_height': '3.205686741', 'storeys': '3', 'door_width': '2.344122252', 'door_height': '2.826364323', 'door_local_x': '0.000000000', 'door_local_z': '6.475034722', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=284
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
