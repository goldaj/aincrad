"""E08302 — Maison-atelier de préparation des petits biscuits à fruit central ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E08302', 'entrance_id': '108302', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+11', 'plan_x': '2343.760000000', 'plan_z': '3097.520000000', 'game_x': '5177.759765625', 'game_y': '0.250000000', 'game_z': '2879.520019531', 'angle_rad': '-2.479065655', 'sx': '1.045000010', 'sy': '0.986113012', 'sz': '1.083620701', 'threshold_x': '5181.172487488', 'threshold_z': '2875.145643616', 'outward_x': '0.615111201', 'outward_z': '-0.788440366', 'shell_width': '17.388800173', 'shell_depth': '11.096275981', 'ground_storey_height': '3.685104325', 'upper_storey_height': '3.066811467', 'storeys': '3', 'door_width': '2.361700024', 'door_height': '2.703921878', 'door_local_x': '0.000000000', 'door_local_z': '5.548137991', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=266
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
