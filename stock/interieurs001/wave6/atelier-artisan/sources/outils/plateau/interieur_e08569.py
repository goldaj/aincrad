"""E08569 — Draps à ourlets cousus ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E08569', 'entrance_id': '108569', 'model': 'Rue2', 'bank': 'ville', 'role_hint': 'Drap', 'roof': 'pots', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+11', 'plan_x': '834.930000000', 'plan_z': '3141.260000000', 'game_x': '3668.929931641', 'game_y': '0.199999988', 'game_z': '2923.260009766', 'angle_rad': '-0.189717304', 'sx': '0.717222209', 'sy': '1.086158752', 'sz': '0.968965506', 'threshold_x': '3669.865502777', 'threshold_z': '2928.132098999', 'outward_x': '0.188581278', 'outward_z': '0.982057586', 'shell_width': '11.934577565', 'shell_depth': '9.922206781', 'ground_storey_height': '4.151298752', 'upper_storey_height': '3.377953720', 'storeys': '2', 'door_width': '1.332598865', 'door_height': '2.898957710', 'door_local_x': '0.000000000', 'door_local_z': '4.961103390', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=275
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
