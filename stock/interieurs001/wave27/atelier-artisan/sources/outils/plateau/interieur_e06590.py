"""E06590 — Maison-atelier de montage des jarres à collerette ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E06590', 'entrance_id': '106590', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+15_+10', 'plan_x': '1081.690000000', 'plan_z': '2792.810000000', 'game_x': '3915.689941406', 'game_y': '0.629999995', 'game_z': '2574.810058594', 'angle_rad': '-0.113271870', 'sx': '0.882777749', 'sy': '0.997515559', 'sz': '1.211206859', 'threshold_x': '3916.390882111', 'threshold_z': '2580.971696777', 'outward_x': '0.113029802', 'outward_z': '0.993591598', 'shell_width': '14.689421744', 'shell_depth': '12.402758238', 'ground_storey_height': '3.819487076', 'upper_storey_height': '3.102273389', 'storeys': '2', 'door_width': '1.995077713', 'door_height': '2.735187663', 'door_local_x': '0.000000000', 'door_local_z': '6.201379119', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=179
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
