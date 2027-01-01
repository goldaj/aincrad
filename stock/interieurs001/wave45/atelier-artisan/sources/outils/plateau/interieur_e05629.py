"""E05629 — Maison-atelier de montage de petits crochets pour linge à double boucle ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E05629', 'entrance_id': '105629', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+09', 'plan_x': '-2202.610000000', 'plan_z': '2634.090000000', 'game_x': '631.390014648', 'game_y': '0.825639963', 'game_z': '2416.090087891', 'angle_rad': '0.333183367', 'sx': '0.749999976', 'sy': '1.044153333', 'sz': '1.206896563', 'threshold_x': '629.369052887', 'threshold_z': '2421.929573364', 'outward_x': '-0.327052981', 'outward_z': '0.945006004', 'shell_width': '12.479999594', 'shell_depth': '12.358620803', 'ground_storey_height': '3.902001004', 'upper_storey_height': '3.247316865', 'storeys': '3', 'door_width': '1.694999945', 'door_height': '2.863068438', 'door_local_x': '0.000000000', 'door_local_z': '6.179310402', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=36
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
