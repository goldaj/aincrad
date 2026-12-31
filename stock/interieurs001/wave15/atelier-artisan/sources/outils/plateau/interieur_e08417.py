"""E08417 — Atelier des étuis de voyage pour lunettes ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E08417', 'entrance_id': '108417', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+11', 'plan_x': '-1969.450000000', 'plan_z': '3116.550000000', 'game_x': '864.549987793', 'game_y': '0.225799993', 'game_z': '2898.550048828', 'angle_rad': '-0.480140073', 'sx': '1.172777817', 'sy': '1.072870612', 'sz': '1.006034462', 'threshold_x': '866.929204559', 'threshold_z': '2903.118534546', 'outward_x': '0.461903415', 'outward_z': '0.886930231', 'shell_width': '19.515022868', 'shell_depth': '10.301792888', 'ground_storey_height': '4.009317478', 'upper_storey_height': '3.336627604', 'storeys': '3', 'door_width': '2.650477866', 'door_height': '2.941811219', 'door_local_x': '0.000000000', 'door_local_z': '5.150896444', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=306
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
