"""E07597 — Maison-atelier de montage des petits supports de semences suspendues ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E07597', 'entrance_id': '107597', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+10', 'plan_x': '-1022.690000000', 'plan_z': '2966.390000000', 'game_x': '1811.310058594', 'game_y': '0.409999996', 'game_z': '2748.389892578', 'angle_rad': '-0.405090919', 'sx': '0.833888870', 'sy': '1.140453935', 'sz': '1.117241399', 'threshold_x': '1813.564432526', 'threshold_z': '2753.647207031', 'outward_x': '0.394102322', 'outward_z': '0.919066570', 'shell_width': '13.875910802', 'shell_depth': '11.440551924', 'ground_storey_height': '4.095370079', 'upper_storey_height': '3.546811737', 'storeys': '3', 'door_width': '1.884588847', 'door_height': '3.127124689', 'door_local_x': '0.000000000', 'door_local_z': '5.720275962', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=218
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
