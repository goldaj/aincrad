"""E05899 — Atelier des potiers de bols à bord dentelé ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E05899', 'entrance_id': '105899', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+09', 'plan_x': '-1133.140000000', 'plan_z': '2678.820000000', 'game_x': '1700.859985352', 'game_y': '0.769999981', 'game_z': '2460.820068359', 'angle_rad': '0.113097337', 'sx': '0.727222198', 'sy': '1.076420188', 'sz': '1.237068922', 'threshold_x': '1700.145176392', 'threshold_z': '2467.113396606', 'outward_x': '-0.112856386', 'outward_z': '0.993611310', 'shell_width': '12.100977373', 'shell_depth': '12.667585764', 'ground_storey_height': '4.121612900', 'upper_storey_height': '3.347666785', 'storeys': '2', 'door_width': '1.643522167', 'door_height': '2.951544155', 'door_local_x': '0.000000000', 'door_local_z': '6.333792882', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=145
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
