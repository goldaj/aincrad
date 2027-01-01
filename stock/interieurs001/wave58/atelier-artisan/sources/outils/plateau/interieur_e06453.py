"""E06453 — Maison-atelier de cadres à tissage à deux losanges ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E06453', 'entrance_id': '106453', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+09', 'plan_x': '-845.250000000', 'plan_z': '2769.470000000', 'game_x': '1988.750000000', 'game_y': '0.659999967', 'game_z': '2551.469970703', 'angle_rad': '-2.694962922', 'sx': '1.411111125', 'sy': '1.049001813', 'sz': '1.245689657', 'threshold_x': '1991.504809265', 'threshold_z': '2545.717664185', 'outward_x': '0.431928321', 'outward_z': '-0.901907936', 'shell_width': '23.480889118', 'shell_depth': '12.755862083', 'ground_storey_height': '3.920119775', 'upper_storey_height': '3.262395638', 'storeys': '3', 'door_width': '3.189111142', 'door_height': '2.876362971', 'door_local_x': '0.000000000', 'door_local_z': '6.377931042', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=161
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
