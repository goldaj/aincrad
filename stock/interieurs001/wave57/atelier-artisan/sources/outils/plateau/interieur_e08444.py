"""E08444 — Maison-atelier de petits étuis à fermeture à deux rivets latéraux ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E08444', 'entrance_id': '108444', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+19_+11', 'plan_x': '2282.010000000', 'plan_z': '3122.710000000', 'game_x': '5116.009765625', 'game_y': '0.219999999', 'game_z': '2904.709960938', 'angle_rad': '-0.457450805', 'sx': '0.751111114', 'sy': '1.027927518', 'sz': '0.942241383', 'threshold_x': '5118.140467072', 'threshold_z': '2909.038211060', 'outward_x': '0.441662454', 'outward_z': '0.897181295', 'shell_width': '12.498488935', 'shell_depth': '9.648551761', 'ground_storey_height': '3.935934466', 'upper_storey_height': '3.196854581', 'storeys': '2', 'door_width': '1.697511117', 'door_height': '2.818577254', 'door_local_x': '0.000000000', 'door_local_z': '4.824275881', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=236
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
