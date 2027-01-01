"""E09335 — Maison-atelier de figurines de petits ours debout ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E09335', 'entrance_id': '109335', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+11', 'plan_x': '-937.830000000', 'plan_z': '3256.720000000', 'game_x': '1896.170043945', 'game_y': '0.049999997', 'game_z': '3038.719970703', 'angle_rad': '0.490088476', 'sx': '0.819999996', 'sy': '1.068513632', 'sz': '1.198275899', 'threshold_x': '1893.282194214', 'threshold_z': '3044.132979736', 'outward_x': '-0.470703951', 'outward_z': '0.882291216', 'shell_width': '13.644799940', 'shell_depth': '12.270345205', 'ground_storey_height': '3.837032452', 'upper_storey_height': '3.323077395', 'storeys': '3', 'door_width': '1.853199992', 'door_height': '2.929864378', 'door_local_x': '0.000000000', 'door_local_z': '6.135172603', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=276
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
