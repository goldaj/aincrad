"""E08389 — Porte-plumes et encriers ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E08389', 'entrance_id': '108389', 'model': 'Rue4', 'bank': 'ville', 'role_hint': 'Livre', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+09_+11', 'plan_x': '-274.300000000', 'plan_z': '3112.610000000', 'game_x': '2559.699951172', 'game_y': '0.231559992', 'game_z': '2894.610107422', 'angle_rad': '0.327772834', 'sx': '0.927777789', 'sy': '0.956269979', 'sz': '1.210344824', 'threshold_x': '2557.704929657', 'threshold_z': '2900.477156982', 'outward_x': '-0.321935233', 'outward_z': '0.946761694', 'shell_width': '15.438222401', 'shell_depth': '12.393930997', 'ground_storey_height': '3.782047769', 'upper_storey_height': '2.973999636', 'storeys': '2', 'door_width': '1.723811131', 'door_height': '2.552284575', 'door_local_x': '0.000000000', 'door_local_z': '6.196965499', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=300
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
