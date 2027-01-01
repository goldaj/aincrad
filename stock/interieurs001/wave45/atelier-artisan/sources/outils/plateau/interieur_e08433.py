"""E08433 — Maison-atelier de préparation des tartes à trois points de crème ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E08433', 'entrance_id': '108433', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+00_+11', 'plan_x': '-2582.110000000', 'plan_z': '3119.560000000', 'game_x': '251.889999390', 'game_y': '0.219999999', 'game_z': '2901.560058594', 'angle_rad': '-0.648564342', 'sx': '1.000000015', 'sy': '1.063293576', 'sz': '1.049999989', 'threshold_x': '255.137333984', 'threshold_z': '2905.844471436', 'outward_x': '0.604042879', 'outward_z': '0.796951818', 'shell_width': '16.640000251', 'shell_depth': '10.751999883', 'ground_storey_height': '3.818287232', 'upper_storey_height': '3.306843022', 'storeys': '3', 'door_width': '2.260000034', 'door_height': '2.915550986', 'door_local_x': '0.000000000', 'door_local_z': '5.375999941', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=300
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
