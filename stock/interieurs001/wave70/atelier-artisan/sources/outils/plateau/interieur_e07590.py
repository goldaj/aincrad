"""E07590 — Maison-atelier de pots à tiges en arc et trois feuilles ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E07590', 'entrance_id': '107590', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+10', 'plan_x': '856.500000000', 'plan_z': '2964.830000000', 'game_x': '3690.500000000', 'game_y': '0.412680000', 'game_z': '2746.830078125', 'angle_rad': '2.923251964', 'sx': '0.909444442', 'sy': '0.982246935', 'sz': '0.994827613', 'threshold_x': '3689.396693192', 'threshold_z': '2741.857489929', 'outward_x': '-0.216610007', 'outward_z': '-0.976258216', 'shell_width': '15.133155520', 'shell_depth': '10.187034756', 'ground_storey_height': '3.527248745', 'upper_storey_height': '3.054787969', 'storeys': '3', 'door_width': '2.055344440', 'door_height': '2.693321097', 'door_local_x': '0.000000000', 'door_local_z': '5.093517378', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=200
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
