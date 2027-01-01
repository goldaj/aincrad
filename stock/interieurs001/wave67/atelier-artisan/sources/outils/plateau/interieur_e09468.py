"""E09468 — Maison-atelier de boîtes à laine et petit fuseau ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E09468', 'entrance_id': '109468', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+11', 'plan_x': '-1936.140000000', 'plan_z': '3274.000000000', 'game_x': '897.859985352', 'game_y': '0.029999999', 'game_z': '3056.000000000', 'angle_rad': '-0.515744804', 'sx': '1.047777799', 'sy': '0.975879252', 'sz': '0.932758611', 'threshold_x': '900.215290833', 'threshold_z': '3060.154524841', 'outward_x': '0.493182910', 'outward_z': '0.869925639', 'shell_width': '17.435022576', 'shell_depth': '9.551448176', 'ground_storey_height': '3.504382394', 'upper_storey_height': '3.034984474', 'storeys': '3', 'door_width': '2.367977826', 'door_height': '2.675860909', 'door_local_x': '0.000000000', 'door_local_z': '4.775724088', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=345
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
