"""E08731 — Maison-atelier de pains ovales à deux grains sur deux entailles ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E08731', 'entrance_id': '108731', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+03_+11', 'plan_x': '-1872.730000000', 'plan_z': '3167.050000000', 'game_x': '961.270019531', 'game_y': '0.159999996', 'game_z': '2949.050048828', 'angle_rad': '2.642428515', 'sx': '0.931666686', 'sy': '1.075795531', 'sz': '1.153448284', 'threshold_x': '958.443030396', 'threshold_z': '2943.864984131', 'outward_x': '-0.478691834', 'outward_z': '-0.877982989', 'shell_width': '15.502933658', 'shell_depth': '11.811310425', 'ground_storey_height': '4.020247900', 'upper_storey_height': '3.345724102', 'storeys': '3', 'door_width': '2.105566711', 'door_height': '2.949831347', 'door_local_x': '0.000000000', 'door_local_z': '5.905655212', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=199
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
