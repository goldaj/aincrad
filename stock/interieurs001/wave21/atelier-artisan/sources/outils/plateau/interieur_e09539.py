"""E09539 — Maison-atelier de sculpture de petits oiseaux de bois ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E09539', 'entrance_id': '109539', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+11', 'plan_x': '2311.780000000', 'plan_z': '3283.340000000', 'game_x': '5145.779785156', 'game_y': '0.018640000', 'game_z': '3065.340087891', 'angle_rad': '-0.501607614', 'sx': '0.702777774', 'sy': '1.065378904', 'sz': '1.131034493', 'threshold_x': '5148.564255066', 'threshold_z': '3070.417608032', 'outward_x': '0.480835733', 'outward_z': '0.876810697', 'shell_width': '11.694222157', 'shell_depth': '11.581793206', 'ground_storey_height': '3.825775645', 'upper_storey_height': '3.313328393', 'storeys': '3', 'door_width': '1.588277769', 'door_height': '2.921268956', 'door_local_x': '0.000000000', 'door_local_z': '5.790896603', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=297
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
