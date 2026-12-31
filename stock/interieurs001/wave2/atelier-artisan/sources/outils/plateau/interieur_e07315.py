"""E07315 — Ceintures du voyageur ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E07315', 'entrance_id': '107315', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+10', 'plan_x': '958.230000000', 'plan_z': '2917.380000000', 'game_x': '3792.229980469', 'game_y': '0.469999999', 'game_z': '2699.379882812', 'angle_rad': '-0.090582586', 'sx': '1.433888880', 'sy': '1.072537422', 'sz': '1.139655181', 'threshold_x': '3792.757810478', 'threshold_z': '2705.190994873', 'outward_x': '0.090458762', 'outward_z': '0.995900202', 'shell_width': '23.859910964', 'shell_depth': '11.670069048', 'ground_storey_height': '3.851481883', 'upper_storey_height': '3.335591383', 'storeys': '3', 'door_width': '3.240588869', 'door_height': '2.940897612', 'door_local_x': '0.000000000', 'door_local_z': '5.835034524', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=183
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
