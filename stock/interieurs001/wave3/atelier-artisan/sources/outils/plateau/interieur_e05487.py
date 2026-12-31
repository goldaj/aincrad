"""E05487 — Semis et jardinières ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E05487', 'entrance_id': '105487', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+09_+09', 'plan_x': '-322.460000000', 'plan_z': '2611.530000000', 'game_x': '2511.540039062', 'game_y': '0.855879962', 'game_z': '2393.530029297', 'angle_rad': '0.604582082', 'sx': '1.274999958', 'sy': '1.016484499', 'sz': '0.869827603', 'threshold_x': '2509.008578491', 'threshold_z': '2397.194114990', 'outward_x': '-0.568418288', 'outward_z': '0.822739722', 'shell_width': '21.215999297', 'shell_depth': '8.907034656', 'ground_storey_height': '3.798602573', 'upper_storey_height': '3.161266792', 'storeys': '3', 'door_width': '2.881499905', 'door_height': '2.787200496', 'door_local_x': '0.000000000', 'door_local_z': '4.453517328', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=77
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
