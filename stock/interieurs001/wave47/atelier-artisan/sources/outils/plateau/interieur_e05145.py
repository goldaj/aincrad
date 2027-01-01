"""E05145 — Maison-atelier de fabrication des petites boîtes à compartiment hexagonal ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E05145', 'entrance_id': '105145', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+09', 'plan_x': '656.340000000', 'plan_z': '2556.620000000', 'game_x': '3490.340087891', 'game_y': '0.919999957', 'game_z': '2338.620117188', 'angle_rad': '-2.491806593', 'sx': '1.068333339', 'sy': '1.011763215', 'sz': '1.194827551', 'threshold_x': '3494.041284180', 'threshold_z': '2333.749269104', 'outward_x': '0.605016079', 'outward_z': '-0.796213253', 'shell_width': '17.777066769', 'shell_depth': '12.235034127', 'ground_storey_height': '3.780959135', 'upper_storey_height': '3.146583599', 'storeys': '3', 'door_width': '2.414433347', 'door_height': '2.774254736', 'door_local_x': '0.000000000', 'door_local_z': '6.117517064', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=15
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
