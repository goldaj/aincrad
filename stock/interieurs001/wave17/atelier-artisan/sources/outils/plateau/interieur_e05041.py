"""E05041 — Atelier des artisans de dessous de plat à claire-voie ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E05041', 'entrance_id': '105041', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+09', 'plan_x': '669.740000000', 'plan_z': '2541.140000000', 'game_x': '3503.739990234', 'game_y': '0.939999998', 'game_z': '2323.139892578', 'angle_rad': '-2.452362121', 'sx': '1.213333350', 'sy': '0.995377302', 'sz': '1.013793120', 'threshold_x': '3507.040932007', 'threshold_z': '2319.134105835', 'outward_x': '0.635943545', 'outward_z': '-0.771735582', 'shell_width': '20.189866946', 'shell_depth': '10.381241548', 'ground_storey_height': '3.719724978', 'upper_storey_height': '3.095623410', 'storeys': '3', 'door_width': '2.742133371', 'door_height': '2.729324563', 'door_local_x': '0.000000000', 'door_local_z': '5.190620774', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=94
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
