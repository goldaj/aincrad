"""E05621 — Atelier des porte-lanternes de table ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E05621', 'entrance_id': '105621', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+09', 'plan_x': '508.060000000', 'plan_z': '2632.360000000', 'game_x': '3342.060058594', 'game_y': '0.829999983', 'game_z': '2414.360107422', 'angle_rad': '-2.454805597', 'sx': '0.708333355', 'sy': '1.020446658', 'sz': '1.194827590', 'threshold_x': '3345.938906555', 'threshold_z': '2409.629509583', 'outward_x': '0.634055932', 'outward_z': '-0.773287188', 'shell_width': '11.786667029', 'shell_depth': '12.235034520', 'ground_storey_height': '4.113420479', 'upper_storey_height': '3.173589107', 'storeys': '2', 'door_width': '1.600833383', 'door_height': '2.798064737', 'door_local_x': '0.000000000', 'door_local_z': '6.117517260', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=136
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
