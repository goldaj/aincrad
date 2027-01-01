"""E07710 — Maison-atelier des biscuits à garniture de fruits ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E07710', 'entrance_id': '107710', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+10', 'plan_x': '-480.620000000', 'plan_z': '2987.840000000', 'game_x': '2353.379882812', 'game_y': '0.380640000', 'game_z': '2769.840087891', 'angle_rad': '-2.807885699', 'sx': '1.238333335', 'sy': '1.063220143', 'sz': '0.896551707', 'threshold_x': '2354.883439789', 'threshold_z': '2765.502971191', 'outward_x': '0.327547730', 'outward_z': '-0.944834633', 'shell_width': '20.605866697', 'shell_depth': '9.180689483', 'ground_storey_height': '3.818023535', 'upper_storey_height': '3.306614646', 'storeys': '3', 'door_width': '2.798633337', 'door_height': '2.915349633', 'door_local_x': '0.000000000', 'door_local_z': '4.590344741', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=256
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
