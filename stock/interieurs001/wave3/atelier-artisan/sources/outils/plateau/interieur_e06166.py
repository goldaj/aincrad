"""E06166 — Petits biscuits aux herbes ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E06166', 'entrance_id': '106166', 'model': 'Rue1', 'bank': 'ville', 'role_hint': 'Pain', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+06_+09', 'plan_x': '-1239.880000000', 'plan_z': '2722.640000000', 'game_x': '1594.119995117', 'game_y': '0.719999969', 'game_z': '2504.639892578', 'angle_rad': '-2.679778539', 'sx': '0.928333354', 'sy': '1.096916318', 'sz': '1.012931027', 'threshold_x': '1596.430828552', 'threshold_z': '2499.996963501', 'outward_x': '0.445572918', 'outward_z': '-0.895245651', 'shell_width': '15.447467005', 'shell_depth': '10.372413717', 'ground_storey_height': '4.101370113', 'upper_storey_height': '3.411409749', 'storeys': '3', 'door_width': '1.724843371', 'door_height': '2.927669653', 'door_local_x': '0.000000000', 'door_local_z': '5.186206859', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=143
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
