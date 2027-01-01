"""E07830 — Maison-atelier de préparation des pots à feuilles en éventail double ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E07830', 'entrance_id': '107830', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+10', 'plan_x': '829.600000000', 'plan_z': '3011.030000000', 'game_x': '3663.600097656', 'game_y': '0.359999985', 'game_z': '2793.030029297', 'angle_rad': '-0.175231067', 'sx': '1.264444412', 'sy': '1.095302105', 'sz': '1.205172462', 'threshold_x': '3664.675832825', 'threshold_z': '2799.106019287', 'outward_x': '0.174335671', 'outward_z': '0.984686282', 'shell_width': '21.040355021', 'shell_depth': '12.340966010', 'ground_storey_height': '4.093143966', 'upper_storey_height': '3.406389546', 'storeys': '3', 'door_width': '2.857644372', 'door_height': '3.003318372', 'door_local_x': '0.000000000', 'door_local_z': '6.170483005', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=246
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
