"""E06352 — Maison-atelier de chandeliers à trois coupelles et barre en V ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E06352', 'entrance_id': '106352', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+09', 'plan_x': '-589.750000000', 'plan_z': '2752.670000000', 'game_x': '2244.250000000', 'game_y': '0.680000007', 'game_z': '2534.669921875', 'angle_rad': '0.374896713', 'sx': '0.768888883', 'sy': '1.047137141', 'sz': '0.879310363', 'threshold_x': '2242.601448517', 'threshold_z': '2538.859301758', 'outward_x': '-0.366176418', 'outward_z': '0.930545448', 'shell_width': '12.794311005', 'shell_depth': '9.004138114', 'ground_storey_height': '3.913151497', 'upper_storey_height': '3.256596509', 'storeys': '3', 'door_width': '1.737688874', 'door_height': '2.871250041', 'door_local_x': '0.000000000', 'door_local_z': '4.502069057', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=102
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
