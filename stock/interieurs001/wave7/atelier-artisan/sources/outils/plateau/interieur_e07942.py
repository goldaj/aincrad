"""E07942 — Bobines de trois couleurs ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E07942', 'entrance_id': '107942', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+04_+10', 'plan_x': '-1642.710000000', 'plan_z': '3031.850000000', 'game_x': '1191.290039062', 'game_y': '0.329999983', 'game_z': '2813.850097656', 'angle_rad': '0.662352458', 'sx': '0.986111080', 'sy': '1.149911761', 'sz': '1.077586239', 'threshold_x': '1187.897081299', 'threshold_z': '2818.200705872', 'outward_x': '-0.614973578', 'outward_z': '0.788547715', 'shell_width': '16.408888379', 'shell_depth': '11.034483083', 'ground_storey_height': '4.129333135', 'upper_storey_height': '3.576225578', 'storeys': '3', 'door_width': '2.228611042', 'door_height': '3.153058049', 'door_local_x': '0.000000000', 'door_local_z': '5.517241542', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=261
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
