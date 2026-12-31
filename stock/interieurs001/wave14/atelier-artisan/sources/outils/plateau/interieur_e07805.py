"""E07805 — Atelier des coupes à compote ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E07805', 'entrance_id': '107805', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+20_+10', 'plan_x': '2446.980000000', 'plan_z': '3005.100000000', 'game_x': '5280.979980469', 'game_y': '0.361599982', 'game_z': '2787.100097656', 'angle_rad': '-2.562317872', 'sx': '0.694999984', 'sy': '0.993946016', 'sz': '1.183620700', 'threshold_x': '5284.297404175', 'threshold_z': '2782.028611450', 'outward_x': '0.547417175', 'outward_z': '-0.836859867', 'shell_width': '11.564799729', 'shell_depth': '12.120275968', 'ground_storey_height': '4.006596390', 'upper_storey_height': '3.091172109', 'storeys': '2', 'door_width': '1.570699963', 'door_height': '2.725399975', 'door_local_x': '0.000000000', 'door_local_z': '6.060137984', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=265
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
