"""E07055 — Maison-atelier de bobines à fil rond et bague à liseré ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E07055', 'entrance_id': '107055', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+10', 'plan_x': '1878.120000000', 'plan_z': '2871.740000000', 'game_x': '4712.120117188', 'game_y': '0.529999971', 'game_z': '2653.739990234', 'angle_rad': '0.287630256', 'sx': '1.371111156', 'sy': '1.094270945', 'sz': '0.895689680', 'threshold_x': '4710.819177399', 'threshold_z': '2658.137525940', 'outward_x': '-0.283680632', 'outward_z': '0.958918818', 'shell_width': '22.815289631', 'shell_depth': '9.171862323', 'ground_storey_height': '4.089290520', 'upper_storey_height': '3.403182638', 'storeys': '3', 'door_width': '3.098711212', 'door_height': '3.000490930', 'door_local_x': '0.000000000', 'door_local_z': '4.585931161', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=192
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
