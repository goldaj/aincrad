"""E08555 — Maison-atelier de préparation des tartes à quartiers de baies ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E08555', 'entrance_id': '108555', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+20_+11', 'plan_x': '2455.220000000', 'plan_z': '3139.310000000', 'game_x': '5289.220214844', 'game_y': '0.199999988', 'game_z': '2921.310058594', 'angle_rad': '-2.553067611', 'sx': '0.893888889', 'sy': '1.048340678', 'sz': '1.079310367', 'threshold_x': '5292.287928162', 'threshold_z': '2916.713693237', 'outward_x': '0.555134816', 'outward_z': '-0.831760384', 'shell_width': '14.874311110', 'shell_depth': '11.052138162', 'ground_storey_height': '3.917649114', 'upper_storey_height': '3.260339509', 'storeys': '3', 'door_width': '2.020188889', 'door_height': '2.874550140', 'door_local_x': '0.000000000', 'door_local_z': '5.526069081', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=228
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
