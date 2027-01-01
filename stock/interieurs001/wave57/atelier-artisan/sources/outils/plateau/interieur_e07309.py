"""E07309 — Maison-atelier de bobines à deux bandes tressées ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E07309', 'entrance_id': '107309', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+10', 'plan_x': '-2111.480000000', 'plan_z': '2916.590000000', 'game_x': '722.520019531', 'game_y': '0.469999999', 'game_z': '2698.590087891', 'angle_rad': '3.108780465', 'sx': '1.282222233', 'sy': '1.081292987', 'sz': '0.993965519', 'threshold_x': '722.353064861', 'threshold_z': '2693.503723755', 'outward_x': '-0.032806301', 'outward_z': '-0.999461728', 'shell_width': '21.336177956', 'shell_depth': '10.178206911', 'ground_storey_height': '4.040791892', 'upper_storey_height': '3.362821189', 'storeys': '3', 'door_width': '2.897822246', 'door_height': '2.964905370', 'door_local_x': '0.000000000', 'door_local_z': '5.089103456', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=155
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
