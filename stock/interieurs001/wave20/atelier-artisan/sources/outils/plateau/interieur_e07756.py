"""E07756 — Atelier des petits pots à semences à cordon ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E07756', 'entrance_id': '107756', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+17_+10', 'plan_x': '1672.260000000', 'plan_z': '2997.250000000', 'game_x': '4506.259765625', 'game_y': '0.370000005', 'game_z': '2779.250000000', 'angle_rad': '2.837556291', 'sx': '0.835555539', 'sy': '1.043199301', 'sz': '1.202586207', 'threshold_x': '4504.416448517', 'threshold_z': '2773.375155029', 'outward_x': '-0.299373874', 'outward_z': '-0.954135883', 'shell_width': '13.903644163', 'shell_depth': '12.314482757', 'ground_storey_height': '3.994410123', 'upper_storey_height': '3.244349825', 'storeys': '2', 'door_width': '1.888355517', 'door_height': '2.860452483', 'door_local_x': '0.000000000', 'door_local_z': '6.157241378', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=269
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
