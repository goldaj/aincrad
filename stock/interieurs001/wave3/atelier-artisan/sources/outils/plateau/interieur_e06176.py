"""E06176 — Compotes et vergers ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E06176', 'entrance_id': '106176', 'model': 'Rue5', 'bank': 'ville', 'role_hint': 'Fruit', 'roof': 'pots', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+09', 'plan_x': '846.750000000', 'plan_z': '2724.870000000', 'game_x': '3680.750000000', 'game_y': '0.712520003', 'game_z': '2506.870117188', 'angle_rad': '2.582563705', 'sx': '1.412222204', 'sy': '1.017107725', 'sz': '1.035344835', 'threshold_x': '3677.938562927', 'threshold_z': '2502.376114807', 'outward_x': '-0.530363219', 'outward_z': '-0.847770520', 'shell_width': '23.499377469', 'shell_depth': '10.601931109', 'ground_storey_height': '4.008421545', 'upper_storey_height': '3.163205025', 'storeys': '2', 'door_width': '2.623908854', 'door_height': '2.714660518', 'door_local_x': '0.000000000', 'door_local_z': '5.300965554', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=164
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
