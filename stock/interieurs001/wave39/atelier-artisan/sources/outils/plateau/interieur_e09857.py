"""E09857 — Maison-atelier de montage des plateaux de repas avec deux fruits et coupe ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E09857', 'entrance_id': '109857', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+12', 'plan_x': '-1340.800000000', 'plan_z': '3332.270000000', 'game_x': '1493.199951172', 'game_y': '-0.039999999', 'game_z': '3114.270019531', 'angle_rad': '-0.274016684', 'sx': '0.908888909', 'sy': '0.981356204', 'sz': '1.147413802', 'threshold_x': '1494.789663544', 'threshold_z': '3119.925601196', 'outward_x': '0.270600438', 'outward_z': '0.962691749', 'shell_width': '15.123911453', 'shell_depth': '11.749517334', 'ground_storey_height': '3.667328133', 'upper_storey_height': '3.052017793', 'storeys': '3', 'door_width': '2.054088935', 'door_height': '2.690878710', 'door_local_x': '0.000000000', 'door_local_z': '5.874758667', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=379
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
