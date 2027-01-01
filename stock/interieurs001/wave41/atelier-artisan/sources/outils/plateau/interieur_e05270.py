"""E05270 — Maison-atelier de montage des petits pieds de coupe à trois arches ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E05270', 'entrance_id': '105270', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+12_+09', 'plan_x': '438.200000000', 'plan_z': '2576.650000000', 'game_x': '3272.199951172', 'game_y': '0.895399988', 'game_z': '2358.649902344', 'angle_rad': '0.687485183', 'sx': '0.839999975', 'sy': '1.025652170', 'sz': '1.030172393', 'threshold_x': '3268.852787476', 'threshold_z': '2362.726256409', 'outward_x': '-0.634595629', 'outward_z': '0.772844349', 'shell_width': '13.977599582', 'shell_depth': '10.548965309', 'ground_storey_height': '3.927222160', 'upper_storey_height': '3.189778249', 'storeys': '2', 'door_width': '1.898399943', 'door_height': '2.812338251', 'door_local_x': '0.000000000', 'door_local_z': '5.274482654', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=76
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
