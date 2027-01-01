"""E06036 — Maison-atelier de coffrets à devanture à trois pastilles ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E06036', 'entrance_id': '106036', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+09', 'plan_x': '530.680000000', 'plan_z': '2700.590000000', 'game_x': '3364.679931641', 'game_y': '0.740000010', 'game_z': '2482.590087891', 'angle_rad': '0.745430112', 'sx': '1.144444415', 'sy': '1.124025464', 'sz': '1.028448283', 'threshold_x': '3361.108301392', 'threshold_z': '2486.459271545', 'outward_x': '-0.678287918', 'outward_z': '0.734796230', 'shell_width': '19.043555068', 'shell_depth': '10.531310420', 'ground_storey_height': '4.036375441', 'upper_storey_height': '3.495719193', 'storeys': '3', 'door_width': '2.586444378', 'door_height': '3.082077822', 'door_local_x': '0.000000000', 'door_local_z': '5.265655210', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=33
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
