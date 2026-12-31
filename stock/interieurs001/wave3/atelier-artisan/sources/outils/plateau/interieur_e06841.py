"""E06841 — Horloges de table du quartier ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E06841', 'entrance_id': '106841', 'model': 'Rue0', 'bank': 'ville', 'role_hint': 'Cadran', 'roof': 'ardoise', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+10', 'plan_x': '-1018.710000000', 'plan_z': '2834.140000000', 'game_x': '1815.290039062', 'game_y': '0.575439990', 'game_z': '2616.139892578', 'angle_rad': '-2.681000244', 'sx': '1.004444434', 'sy': '0.984818220', 'sz': '0.896551741', 'threshold_x': '1817.330350189', 'threshold_z': '2612.027910461', 'outward_x': '0.444478859', 'outward_z': '-0.895789341', 'shell_width': '16.713955379', 'shell_depth': '9.180689826', 'ground_storey_height': '3.919576516', 'upper_storey_height': '3.062784665', 'storeys': '2', 'door_width': '1.866257758', 'door_height': '2.628479830', 'door_local_x': '0.000000000', 'door_local_z': '4.590344913', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=183
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
