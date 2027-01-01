"""E07182 — Maison-atelier de montage des mini pelotes sur plateau ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E07182', 'entrance_id': '107182', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+10', 'plan_x': '1365.810000000', 'plan_z': '2896.030000000', 'game_x': '4199.810058594', 'game_y': '0.500000000', 'game_z': '2678.030029297', 'angle_rad': '2.870717555', 'sx': '1.410000060', 'sy': '1.033792853', 'sz': '0.856896571', 'threshold_x': '4198.636125183', 'threshold_z': '2673.802692871', 'outward_x': '-0.267574729', 'outward_z': '-0.963537111', 'shell_width': '23.462400997', 'shell_depth': '8.774620883', 'ground_storey_height': '3.863283893', 'upper_storey_height': '3.215095774', 'storeys': '3', 'door_width': '3.186600135', 'door_height': '2.834660004', 'door_local_x': '0.000000000', 'door_local_z': '4.387310441', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=114
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
