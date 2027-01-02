"""E06647 — Maison-atelier de cadres à tissage à deux bandes en escalier ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E06647', 'entrance_id': '106647', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+10', 'plan_x': '-1227.250000000', 'plan_z': '2802.370000000', 'game_x': '1606.750000000', 'game_y': '0.620000005', 'game_z': '2584.370117188', 'angle_rad': '-0.334579620', 'sx': '1.161666699', 'sy': '0.961362064', 'sz': '0.849999990', 'threshold_x': '1608.179075470', 'threshold_z': '2588.480791931', 'outward_x': '0.328372130', 'outward_z': '0.944548434', 'shell_width': '19.330133872', 'shell_depth': '8.703999896', 'ground_storey_height': '3.452251171', 'upper_storey_height': '2.989836019', 'storeys': '3', 'door_width': '2.625366740', 'door_height': '2.636054779', 'door_local_x': '0.000000000', 'door_local_z': '4.351999948', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=161
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
