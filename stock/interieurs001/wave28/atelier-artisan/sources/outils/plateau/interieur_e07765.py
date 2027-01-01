"""E07765 — Maison-atelier de préparation des petits pains à couronne ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E07765', 'entrance_id': '107765', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+10', 'plan_x': '-1834.080000000', 'plan_z': '3000.050000000', 'game_x': '999.919982910', 'game_y': '0.370000005', 'game_z': '2782.050048828', 'angle_rad': '-2.506990933', 'sx': '1.227222235', 'sy': '0.954570413', 'sz': '1.018103468', 'threshold_x': '1003.010361633', 'threshold_z': '2777.852228699', 'outward_x': '0.592856824', 'outward_z': '-0.805307883', 'shell_width': '20.420977998', 'shell_depth': '10.425379512', 'ground_storey_height': '3.567229632', 'upper_storey_height': '2.968713983', 'storeys': '3', 'door_width': '2.773522252', 'door_height': '2.617432071', 'door_local_x': '0.000000000', 'door_local_z': '5.212689756', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=203
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
