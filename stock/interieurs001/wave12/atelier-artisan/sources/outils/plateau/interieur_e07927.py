"""E07927 — Atelier des bols et cuillères pour sauces ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E07927', 'entrance_id': '107927', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+17_+10', 'plan_x': '1583.170000000', 'plan_z': '3028.530000000', 'game_x': '4417.169921875', 'game_y': '0.329999983', 'game_z': '2810.530029297', 'angle_rad': '2.874731818', 'sx': '0.877222250', 'sy': '1.003384590', 'sz': '1.222413838', 'threshold_x': '4415.519457855', 'threshold_z': '2804.492808838', 'outward_x': '-0.263704692', 'outward_z': '-0.964603460', 'shell_width': '14.596978236', 'shell_depth': '12.517517701', 'ground_storey_height': '3.749648213', 'upper_storey_height': '3.120526075', 'storeys': '3', 'door_width': '1.982522284', 'door_height': '2.751280546', 'door_local_x': '0.000000000', 'door_local_z': '6.258758851', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=290
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
