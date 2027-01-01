"""E05393 — Maison-atelier de montage des petits supports de vaisselle à patin rond ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E05393', 'entrance_id': '105393', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+09', 'plan_x': '733.000000000', 'plan_z': '2597.050000000', 'game_x': '3567.000000000', 'game_y': '0.870000005', 'game_z': '2379.050048828', 'angle_rad': '-0.561821476', 'sx': '1.288888867', 'sy': '1.014255881', 'sz': '1.050862059', 'threshold_x': '3569.866300049', 'threshold_z': '2383.603418579', 'outward_x': '0.532728571', 'outward_z': '0.846286163', 'shell_width': '21.447110753', 'shell_depth': '10.760827488', 'ground_storey_height': '4.088465458', 'upper_storey_height': '3.154335791', 'storeys': '2', 'door_width': '2.912888840', 'door_height': '2.781089627', 'door_local_x': '0.000000000', 'door_local_z': '5.380413744', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=102
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
