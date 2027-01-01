"""E05967 — Maison-atelier de montage des petits supports de vaisselle rectangulaires ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E05967', 'entrance_id': '105967', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+09', 'plan_x': '-1406.960000000', 'plan_z': '2689.860000000', 'game_x': '1427.040039062', 'game_y': '0.759999990', 'game_z': '2471.860107422', 'angle_rad': '-2.846632021', 'sx': '1.117777789', 'sy': '0.989143908', 'sz': '0.999137950', 'threshold_x': '1428.527151184', 'threshold_z': '2466.965444946', 'outward_x': '0.290702183', 'outward_z': '-0.956813587', 'shell_width': '18.599822411', 'shell_depth': '10.231172604', 'ground_storey_height': '3.987239093', 'upper_storey_height': '3.076237554', 'storeys': '2', 'door_width': '2.526177803', 'door_height': '2.712232596', 'door_local_x': '0.000000000', 'door_local_z': '5.115586302', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=94
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
