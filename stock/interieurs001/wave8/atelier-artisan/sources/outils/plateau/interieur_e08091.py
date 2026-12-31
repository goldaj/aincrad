"""E08091 — Atelier des arrosoirs miniatures ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E08091', 'entrance_id': '108091', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+01_+11', 'plan_x': '-2378.140000000', 'plan_z': '3060.700000000', 'game_x': '455.859985352', 'game_y': '0.299999982', 'game_z': '2842.699951172', 'angle_rad': '-2.812598082', 'sx': '1.213333296', 'sy': '0.969347000', 'sz': '1.112068949', 'threshold_x': '457.699602509', 'threshold_z': '2837.311529541', 'outward_x': '0.323091687', 'outward_z': '-0.946367668', 'shell_width': '20.189866047', 'shell_depth': '11.387586040', 'ground_storey_height': '3.622449739', 'upper_storey_height': '3.014669170', 'storeys': '3', 'door_width': '2.742133249', 'door_height': '2.657949474', 'door_local_x': '0.000000000', 'door_local_z': '5.693793020', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=227
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
