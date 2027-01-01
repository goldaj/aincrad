"""E09551 — Maison-atelier de maquettes de petits porches à deux traverses diagonales ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E09551', 'entrance_id': '109551', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+11', 'plan_x': '720.220000000', 'plan_z': '3284.310000000', 'game_x': '3554.219970703', 'game_y': '0.014760000', 'game_z': '3066.310058594', 'angle_rad': '0.251851008', 'sx': '0.717222215', 'sy': '1.014780998', 'sz': '1.209482769', 'threshold_x': '3552.676805420', 'threshold_z': '3072.307252808', 'outward_x': '-0.249196999', 'outward_z': '0.968452815', 'shell_width': '11.934577657', 'shell_depth': '12.385103557', 'ground_storey_height': '3.792236590', 'upper_storey_height': '3.155968904', 'storeys': '3', 'door_width': '1.620922206', 'door_height': '2.782529497', 'door_local_x': '0.000000000', 'door_local_z': '6.192551779', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=320
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
