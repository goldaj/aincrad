"""E09487 — Atelier des supports de brosses de toilette ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E09487', 'entrance_id': '109487', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+04_+11', 'plan_x': '-1694.070000000', 'plan_z': '3276.450000000', 'game_x': '1139.930053711', 'game_y': '0.026200000', 'game_z': '3058.449951172', 'angle_rad': '0.116064399', 'sx': '1.189999941', 'sy': '0.963709354', 'sz': '0.877586194', 'threshold_x': '1139.409718437', 'threshold_z': '3062.912962341', 'outward_x': '-0.115803992', 'outward_z': '0.993272085', 'shell_width': '19.801599018', 'shell_depth': '8.986482626', 'ground_storey_height': '3.690043118', 'upper_storey_height': '2.997136092', 'storeys': '2', 'door_width': '2.689399867', 'door_height': '2.642491050', 'door_local_x': '0.000000000', 'door_local_z': '4.493241313', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=375
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
