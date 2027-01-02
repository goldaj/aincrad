"""E09282 — Maison-atelier de maquettes de maison à deux pignons ouverts distincts ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E09282', 'entrance_id': '109282', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+11', 'plan_x': '-1040.820000000', 'plan_z': '3248.380000000', 'game_x': '1793.180053711', 'game_y': '0.059999999', 'game_z': '3030.379882812', 'angle_rad': '-2.678731334', 'sx': '1.020555564', 'sy': '0.931777775', 'sz': '1.084482741', 'threshold_x': '1795.659324493', 'threshold_z': '3025.411578674', 'outward_x': '0.446510178', 'outward_z': '-0.894778554', 'shell_width': '16.982044583', 'shell_depth': '11.105103263', 'ground_storey_height': '3.346013991', 'upper_storey_height': '2.897828881', 'storeys': '3', 'door_width': '2.306455574', 'door_height': '2.554934660', 'door_local_x': '0.000000000', 'door_local_z': '5.552551632', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=342
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
