"""E09810 — Atelier des porte-serviettes en bois ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E09810', 'entrance_id': '109810', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+12', 'plan_x': '-1923.630000000', 'plan_z': '3324.170000000', 'game_x': '910.369995117', 'game_y': '-0.029999999', 'game_z': '3106.169921875', 'angle_rad': '2.593035648', 'sx': '1.021666664', 'sy': '1.077778935', 'sz': '1.190517291', 'threshold_x': '907.191484070', 'threshold_z': '3100.968810425', 'outward_x': '-0.521456497', 'outward_z': '-0.853277869', 'shell_width': '17.000533286', 'shell_depth': '12.190897062', 'ground_storey_height': '4.126815544', 'upper_storey_height': '3.351892489', 'storeys': '2', 'door_width': '2.308966660', 'door_height': '2.955269841', 'door_local_x': '0.000000000', 'door_local_z': '6.095448531', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=332
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
