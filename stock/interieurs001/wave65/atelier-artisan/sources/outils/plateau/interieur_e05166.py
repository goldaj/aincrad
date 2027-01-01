"""E05166 — Maison-atelier de coffrets à deux barrettes de façade ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E05166', 'entrance_id': '105166', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+09', 'plan_x': '-2197.090000000', 'plan_z': '2560.990000000', 'game_x': '636.909973145', 'game_y': '0.919999957', 'game_z': '2342.989990234', 'angle_rad': '-2.487617761', 'sx': '0.981111112', 'sy': '1.010618806', 'sz': '1.171551722', 'threshold_x': '640.559042053', 'threshold_z': '2338.229272156', 'outward_x': '0.608345964', 'outward_z': '-0.793671965', 'shell_width': '16.325688899', 'shell_depth': '11.996689631', 'ground_storey_height': '3.776682478', 'upper_storey_height': '3.143024486', 'storeys': '3', 'door_width': '2.217311112', 'door_height': '2.771116766', 'door_local_x': '0.000000000', 'door_local_z': '5.998344815', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=36
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
