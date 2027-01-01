"""E05831 — Maison-atelier de montage de pots à anse courte et bec fin ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E05831', 'entrance_id': '105831', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+09', 'plan_x': '-2169.260000000', 'plan_z': '2667.480000000', 'game_x': '664.739990234', 'game_y': '0.779999971', 'game_z': '2449.479980469', 'angle_rad': '0.357094370', 'sx': '1.303333287', 'sy': '1.096120715', 'sz': '1.111206888', 'threshold_x': '662.751248474', 'threshold_z': '2454.810453491', 'outward_x': '-0.349553380', 'outward_z': '0.936916450', 'shell_width': '21.687465903', 'shell_depth': '11.378758532', 'ground_storey_height': '4.096203112', 'upper_storey_height': '3.408935424', 'storeys': '3', 'door_width': '2.945533230', 'door_height': '3.005563001', 'door_local_x': '0.000000000', 'door_local_z': '5.689379266', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=88
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
