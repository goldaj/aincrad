"""E09623 — Maison-atelier de boîtes à boutons avec deux bols ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E09623', 'entrance_id': '109623', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+12', 'plan_x': '-1915.090000000', 'plan_z': '3295.740000000', 'game_x': '918.909973145', 'game_y': '0.000000000', 'game_z': '3077.739990234', 'angle_rad': '2.626895073', 'sx': '1.163333339', 'sy': '1.047815084', 'sz': '1.005172416', 'threshold_x': '916.376505585', 'threshold_z': '3073.260277405', 'outward_x': '-0.492271633', 'outward_z': '-0.870441635', 'shell_width': '19.357866766', 'shell_depth': '10.292965542', 'ground_storey_height': '3.762703968', 'upper_storey_height': '3.258704913', 'storeys': '3', 'door_width': '2.629133347', 'door_height': '2.873108962', 'door_local_x': '0.000000000', 'door_local_z': '5.146482771', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=306
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
