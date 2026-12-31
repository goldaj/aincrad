"""E07420 — Atelier des grandes semences en coffret ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E07420', 'entrance_id': '107420', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+15_+10', 'plan_x': '1126.280000000', 'plan_z': '2935.450000000', 'game_x': '3960.280029297', 'game_y': '0.450199991', 'game_z': '2717.449951172', 'angle_rad': '-0.187448361', 'sx': '0.828888900', 'sy': '1.042393565', 'sz': '1.107758667', 'threshold_x': '3961.336969604', 'threshold_z': '2723.022323608', 'outward_x': '0.186352563', 'outward_z': '0.982482937', 'shell_width': '13.792711303', 'shell_depth': '11.343448750', 'ground_storey_height': '3.895424753', 'upper_storey_height': '3.241843988', 'storeys': '3', 'door_width': '1.873288915', 'door_height': '2.858243156', 'door_local_x': '0.000000000', 'door_local_z': '5.671724375', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=224
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
