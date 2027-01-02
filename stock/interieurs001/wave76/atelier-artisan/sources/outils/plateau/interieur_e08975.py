"""E08975 — Maison-atelier de broches à trois perles ovales en diagonale ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E08975', 'entrance_id': '108975', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+11', 'plan_x': '-1821.540000000', 'plan_z': '3204.310000000', 'game_x': '1012.460021973', 'game_y': '0.114759997', 'game_z': '2986.310058594', 'angle_rad': '0.667239392', 'sx': '0.767222226', 'sy': '1.045413733', 'sz': '1.054310352', 'threshold_x': '1009.119590149', 'threshold_z': '2990.550419922', 'outward_x': '-0.618819799', 'outward_z': '0.785532976', 'shell_width': '12.766577849', 'shell_depth': '10.796138006', 'ground_storey_height': '3.754080714', 'upper_storey_height': '3.251236708', 'storeys': '3', 'door_width': '1.733922232', 'door_height': '2.866524455', 'door_local_x': '0.000000000', 'door_local_z': '5.398069003', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=315
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
