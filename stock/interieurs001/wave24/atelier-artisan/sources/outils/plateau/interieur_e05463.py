"""E05463 — Maison-atelier de montage des crochets de mur jumelés ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E05463', 'entrance_id': '105463', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+11_+09', 'plan_x': '230.260000000', 'plan_z': '2607.880000000', 'game_x': '3064.260009766', 'game_y': '0.859999955', 'game_z': '2389.879882812', 'angle_rad': '2.655343915', 'sx': '1.095555582', 'sy': '1.111178279', 'sz': '0.998275894', 'threshold_x': '3061.871493835', 'threshold_z': '2385.361135559', 'outward_x': '-0.467312724', 'outward_z': '-0.884092087', 'shell_width': '18.230044879', 'shell_depth': '10.222345150', 'ground_storey_height': '4.152473228', 'upper_storey_height': '3.455764447', 'storeys': '3', 'door_width': '2.475955615', 'door_height': '3.046850841', 'door_local_x': '0.000000000', 'door_local_z': '5.111172575', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=64
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
