"""E06158 — Pains tressés du levant ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E06158', 'entrance_id': '106158', 'model': 'Rue1', 'bank': 'ville', 'role_hint': 'Pain', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+09_+09', 'plan_x': '-389.950000000', 'plan_z': '2720.820000000', 'game_x': '2444.050048828', 'game_y': '0.719999969', 'game_z': '2502.820068359', 'angle_rad': '-2.542595670', 'sx': '0.743333338', 'sy': '1.034523129', 'sz': '1.068103432', 'threshold_x': '2447.133374634', 'threshold_z': '2498.303469238', 'outward_x': '0.563814364', 'outward_z': '-0.825901545', 'shell_width': '12.369066736', 'shell_depth': '10.937379146', 'ground_storey_height': '3.868081981', 'upper_storey_height': '3.217366933', 'storeys': '3', 'door_width': '1.381113341', 'door_height': '2.761142233', 'door_local_x': '0.000000000', 'door_local_z': '5.468689573', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=124
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
