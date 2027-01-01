"""E05802 — Atelier des fabricants de petits marqueurs de porte ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E05802', 'entrance_id': '105802', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+04_+09', 'plan_x': '-1704.670000000', 'plan_z': '2662.810000000', 'game_x': '1129.329956055', 'game_y': '0.789999962', 'game_z': '2444.810058594', 'angle_rad': '0.660781666', 'sx': '1.041666656', 'sy': '0.977698803', 'sz': '1.000862078', 'threshold_x': '1126.184928284', 'threshold_z': '2448.855848694', 'outward_x': '-0.613734175', 'outward_z': '0.789512737', 'shell_width': '17.333333164', 'shell_depth': '10.248827682', 'ground_storey_height': '3.510916401', 'upper_storey_height': '3.040643277', 'storeys': '3', 'door_width': '2.354166644', 'door_height': '2.680850118', 'door_local_x': '0.000000000', 'door_local_z': '5.124413841', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=123
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
