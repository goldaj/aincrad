"""E08397 — Maison-atelier de préparation des petits pots à tiges en éventail ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E08397', 'entrance_id': '108397', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+11', 'plan_x': '-2131.910000000', 'plan_z': '3113.100000000', 'game_x': '702.090026855', 'game_y': '0.229999989', 'game_z': '2895.100097656', 'angle_rad': '0.007155850', 'sx': '0.898888893', 'sy': '0.983892322', 'sz': '1.001724141', 'threshold_x': '702.053326049', 'threshold_z': '2900.228793945', 'outward_x': '-0.007155789', 'outward_z': '0.999974397', 'shell_width': '14.957511177', 'shell_depth': '10.257655205', 'ground_storey_height': '3.676805606', 'upper_storey_height': '3.059905120', 'storeys': '3', 'door_width': '2.031488898', 'door_height': '2.697832746', 'door_local_x': '0.000000000', 'door_local_z': '5.128827602', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=231
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
