"""E05391 — Maison-atelier de montage de petits supports de tasse à pied en H ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E05391', 'entrance_id': '105391', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+06_+09', 'plan_x': '-1053.610000000', 'plan_z': '2595.970000000', 'game_x': '1780.390014648', 'game_y': '0.870000005', 'game_z': '2377.969970703', 'angle_rad': '-0.706509274', 'sx': '0.733333327', 'sy': '1.036682010', 'sz': '1.165517245', 'threshold_x': '1784.263977966', 'threshold_z': '2382.509006653', 'outward_x': '0.649182571', 'outward_z': '0.760632624', 'shell_width': '12.202666567', 'shell_depth': '11.934896588', 'ground_storey_height': '3.874080670', 'upper_storey_height': '3.224081050', 'storeys': '3', 'door_width': '1.657333320', 'door_height': '2.842582071', 'door_local_x': '0.000000000', 'door_local_z': '5.967448294', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=100
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
