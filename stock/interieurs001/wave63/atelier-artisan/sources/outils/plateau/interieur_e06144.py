"""E06144 — Maison-atelier de bourses à poignée et couture en arc ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E06144', 'entrance_id': '106144', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+09', 'plan_x': '-1034.570000000', 'plan_z': '2719.100000000', 'game_x': '1799.430053711', 'game_y': '0.719999969', 'game_z': '2501.100097656', 'angle_rad': '0.098087506', 'sx': '1.211111079', 'sy': '0.986185014', 'sz': '0.990517241', 'threshold_x': '1798.933405304', 'threshold_z': '2506.147168884', 'outward_x': '-0.097930296', 'outward_z': '0.995193276', 'shell_width': '20.152888348', 'shell_depth': '10.142896553', 'ground_storey_height': '3.685373398', 'upper_storey_height': '3.067035394', 'storeys': '3', 'door_width': '2.737111038', 'door_height': '2.704119309', 'door_local_x': '0.000000000', 'door_local_z': '5.071448276', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=132
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
