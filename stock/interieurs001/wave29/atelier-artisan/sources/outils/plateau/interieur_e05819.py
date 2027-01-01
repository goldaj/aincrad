"""E05819 — Maison-atelier de montage des petits porte-bougies à trois tiges ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E05819', 'entrance_id': '105819', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+09', 'plan_x': '1236.860000000', 'plan_z': '2665.700000000', 'game_x': '4070.860107422', 'game_y': '0.779999971', 'game_z': '2447.699951172', 'angle_rad': '3.045250479', 'sx': '1.188888854', 'sy': '0.977789879', 'sz': '1.198275889', 'threshold_x': '4070.269945526', 'threshold_z': '2441.593229370', 'outward_x': '-0.096193205', 'outward_z': '-0.995362681', 'shell_width': '19.783110523', 'shell_depth': '12.270345101', 'ground_storey_height': '3.654000777', 'upper_storey_height': '3.040926523', 'storeys': '3', 'door_width': '2.686888809', 'door_height': '2.681099848', 'door_local_x': '0.000000000', 'door_local_z': '6.135172551', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=140
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
