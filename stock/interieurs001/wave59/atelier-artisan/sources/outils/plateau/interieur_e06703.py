"""E06703 — Maison-atelier de fuseaux à deux rubans en biais ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E06703', 'entrance_id': '106703', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+10', 'plan_x': '1081.840000000', 'plan_z': '2810.770000000', 'game_x': '3915.840087891', 'game_y': '0.610000014', 'game_z': '2592.770019531', 'angle_rad': '-0.113271868', 'sx': '0.781111137', 'sy': '1.050342321', 'sz': '1.074137931', 'threshold_x': '3916.461705017', 'threshold_z': '2598.234362183', 'outward_x': '0.113029801', 'outward_z': '0.993591598', 'shell_width': '12.997689327', 'shell_depth': '10.999172417', 'ground_storey_height': '3.771779276', 'upper_storey_height': '3.266564620', 'storeys': '3', 'door_width': '1.765311171', 'door_height': '2.880038645', 'door_local_x': '0.000000000', 'door_local_z': '5.499586208', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=131
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
