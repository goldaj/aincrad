"""E08365 — Maison-atelier de assemblage des supports d’herbes à trois tiges ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E08365', 'entrance_id': '108365', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+11', 'plan_x': '-1360.550000000', 'plan_z': '3108.390000000', 'game_x': '1473.449951172', 'game_y': '0.239999995', 'game_z': '2890.389892578', 'angle_rad': '-0.307003403', 'sx': '1.162222236', 'sy': '0.991999686', 'sz': '0.995689687', 'threshold_x': '1474.990563965', 'threshold_z': '2895.249461975', 'outward_x': '0.302203512', 'outward_z': '0.953243430', 'shell_width': '19.339378015', 'shell_depth': '10.195862396', 'ground_storey_height': '3.798366797', 'upper_storey_height': '3.085119023', 'storeys': '2', 'door_width': '2.626622254', 'door_height': '2.720063138', 'door_local_x': '0.000000000', 'door_local_z': '5.097931198', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=199
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
