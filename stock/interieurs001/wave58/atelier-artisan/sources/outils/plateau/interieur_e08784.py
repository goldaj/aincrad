"""E08784 — Maison-atelier de figurines d’ours assis stylisés ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E08784', 'entrance_id': '108784', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+11', 'plan_x': '-2151.970000000', 'plan_z': '3174.810000000', 'game_x': '682.030029297', 'game_y': '0.152759999', 'game_z': '2956.810058594', 'angle_rad': '0.384845093', 'sx': '1.153333338', 'sy': '1.083056569', 'sz': '1.237069016', 'threshold_x': '679.652224731', 'threshold_z': '2962.680576782', 'outward_x': '-0.375415564', 'outward_z': '0.926856598', 'shell_width': '19.191466737', 'shell_depth': '12.667586724', 'ground_storey_height': '4.047382399', 'upper_storey_height': '3.368305930', 'storeys': '3', 'door_width': '2.606533343', 'door_height': '2.969741112', 'door_local_x': '0.000000000', 'door_local_z': '6.333793362', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=307
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
