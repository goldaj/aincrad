"""E06069 — Maison-atelier de supports pour lampes à bras en arc ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E06069', 'entrance_id': '106069', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+09', 'plan_x': '-1945.530000000', 'plan_z': '2706.050000000', 'game_x': '888.469970703', 'game_y': '0.729999959', 'game_z': '2488.050048828', 'angle_rad': '2.950479098', 'sx': '1.106666654', 'sy': '1.012337446', 'sz': '0.929310362', 'threshold_x': '887.566164627', 'threshold_z': '2483.378608398', 'outward_x': '-0.189952294', 'outward_z': '-0.981793321', 'shell_width': '18.414933125', 'shell_depth': '9.516138106', 'ground_storey_height': '3.635303769', 'upper_storey_height': '3.148369458', 'storeys': '3', 'door_width': '2.501066638', 'door_height': '2.775829278', 'door_local_x': '0.000000000', 'door_local_z': '4.758069053', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=88
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
