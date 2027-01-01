"""E08712 — Maison-atelier de figurines de petits ours couchés ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E08712', 'entrance_id': '108712', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+11', 'plan_x': '2022.150000000', 'plan_z': '3163.740000000', 'game_x': '4856.149902344', 'game_y': '0.167040005', 'game_z': '2945.739990234', 'angle_rad': '-2.645046504', 'sx': '0.833333338', 'sy': '1.117797971', 'sz': '0.831034467', 'threshold_x': '4858.176899567', 'threshold_z': '2941.998944092', 'outward_x': '0.476391646', 'outward_z': '-0.879233188', 'shell_width': '13.866666749', 'shell_depth': '8.509792943', 'ground_storey_height': '4.177211017', 'upper_storey_height': '3.476351689', 'storeys': '3', 'door_width': '1.883333344', 'door_height': '3.065002036', 'door_local_x': '0.000000000', 'door_local_z': '4.254896471', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=332
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
