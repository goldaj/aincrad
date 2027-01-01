"""E07523 — Maison-atelier de jardinières à casiers en trois triangles ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E07523', 'entrance_id': '107523', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+10', 'plan_x': '1236.240000000', 'plan_z': '2952.690000000', 'game_x': '4070.239990234', 'game_y': '0.429999977', 'game_z': '2734.689941406', 'angle_rad': '-0.140848068', 'sx': '1.336111140', 'sy': '1.080224156', 'sz': '1.096551708', 'threshold_x': '4071.028147888', 'threshold_z': '2740.248688965', 'outward_x': '0.140382835', 'outward_z': '0.990097298', 'shell_width': '22.232889371', 'shell_depth': '11.228689489', 'ground_storey_height': '4.036797672', 'upper_storey_height': '3.359497126', 'storeys': '3', 'door_width': '3.019611177', 'door_height': '2.961974637', 'door_local_x': '0.000000000', 'door_local_z': '5.614344744', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=219
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
