"""E05519 — Maison-atelier de montage de bougeoirs à plateau carré ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E05519', 'entrance_id': '105519', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+11_+09', 'plan_x': '57.150000000', 'plan_z': '2616.180000000', 'game_x': '2891.149902344', 'game_y': '0.847279966', 'game_z': '2398.179931641', 'angle_rad': '2.659881787', 'sx': '0.974999986', 'sy': '0.979615450', 'sz': '1.100000001', 'threshold_x': '2888.540619202', 'threshold_z': '2393.188833008', 'outward_x': '-0.463296029', 'outward_z': '-0.886203583', 'shell_width': '16.223999773', 'shell_depth': '11.264000014', 'ground_storey_height': '3.948829879', 'upper_storey_height': '3.046604049', 'storeys': '2', 'door_width': '2.203499969', 'door_height': '2.686105564', 'door_local_x': '0.000000000', 'door_local_z': '5.632000007', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=142
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
