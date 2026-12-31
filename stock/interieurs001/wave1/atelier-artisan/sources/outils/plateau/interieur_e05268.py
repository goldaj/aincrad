"""E05268 — Métier aux fils d'orage ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E05268', 'entrance_id': '105268', 'model': 'Rue2', 'bank': 'ville', 'role_hint': 'Drap', 'roof': 'pots', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+10_+09', 'plan_x': '-225.980000000', 'plan_z': '2576.480000000', 'game_x': '2608.020019531', 'game_y': '0.896079957', 'game_z': '2358.479980469', 'angle_rad': '0.670555510', 'sx': '1.113333321', 'sy': '1.018322825', 'sz': '1.185344824', 'threshold_x': '2604.248634949', 'threshold_z': '2363.234872742', 'outward_x': '-0.621421312', 'outward_z': '0.783476581', 'shell_width': '18.525866463', 'shell_depth': '12.137930993', 'ground_storey_height': '3.892029839', 'upper_storey_height': '3.166983987', 'storeys': '2', 'door_width': '2.068573311', 'door_height': '2.717903621', 'door_local_x': '0.000000000', 'door_local_z': '6.068965496', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=41
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
