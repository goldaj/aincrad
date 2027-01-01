"""E07484 — Maison-atelier de préparation des pains en trois tronçons ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E07484', 'entrance_id': '107484', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+10', 'plan_x': '797.140000000', 'plan_z': '2945.530000000', 'game_x': '3631.139892578', 'game_y': '0.439879984', 'game_z': '2727.530029297', 'angle_rad': '-0.137881008', 'sx': '1.066666709', 'sy': '0.951715291', 'sz': '1.012069013', 'threshold_x': '3631.852101746', 'threshold_z': '2732.662644653', 'outward_x': '0.137444543', 'outward_z': '0.990509464', 'shell_width': '17.749334031', 'shell_depth': '10.363586695', 'ground_storey_height': '3.836364336', 'upper_storey_height': '2.959834554', 'storeys': '2', 'door_width': '2.410666761', 'door_height': '2.609603327', 'door_local_x': '0.000000000', 'door_local_z': '5.181793347', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=213
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
