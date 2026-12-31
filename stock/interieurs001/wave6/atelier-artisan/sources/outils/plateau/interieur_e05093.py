"""E05093 — Gonds décoratifs et arceaux domestiques ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E05093', 'entrance_id': '105093', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+09', 'plan_x': '-1201.950000000', 'plan_z': '2548.890000000', 'game_x': '1632.050048828', 'game_y': '0.930000007', 'game_z': '2330.889892578', 'angle_rad': '2.444508159', 'sx': '1.187777771', 'sy': '1.021169186', 'sz': '1.013793110', 'threshold_x': '1628.717747803', 'threshold_z': '2326.910154724', 'outward_x': '-0.641985051', 'outward_z': '-0.766717154', 'shell_width': '19.764622102', 'shell_depth': '10.381241450', 'ground_storey_height': '4.116332987', 'upper_storey_height': '3.175836167', 'storeys': '2', 'door_width': '2.684377762', 'door_height': '2.800045907', 'door_local_x': '0.000000000', 'door_local_z': '5.190620725', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=71
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
