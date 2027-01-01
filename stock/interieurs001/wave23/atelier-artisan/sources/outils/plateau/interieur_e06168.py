"""E06168 — Maison-atelier de montage des tasses à anse fine ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E06168', 'entrance_id': '106168', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+16_+09', 'plan_x': '1377.930000000', 'plan_z': '2723.000000000', 'game_x': '4211.930175781', 'game_y': '0.719999969', 'game_z': '2505.000000000', 'angle_rad': '2.985211156', 'sx': '0.703888902', 'sy': '1.019438863', 'sz': '1.148275808', 'threshold_x': '4211.014524689', 'threshold_z': '2499.192569580', 'outward_x': '-0.155744887', 'outward_z': '-0.987797312', 'shell_width': '11.712711334', 'shell_depth': '11.758344272', 'ground_storey_height': '3.809643030', 'upper_storey_height': '3.170454863', 'storeys': '3', 'door_width': '1.590788919', 'door_height': '2.795301362', 'door_local_x': '0.000000000', 'door_local_z': '5.879172136', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=145
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
