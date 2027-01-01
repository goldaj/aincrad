"""E05312 — Maison-atelier de fabrication des petites boîtes à séparation arquée ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E05312', 'entrance_id': '105312', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+09_+09', 'plan_x': '-395.660000000', 'plan_z': '2584.700000000', 'game_x': '2438.340087891', 'game_y': '0.883199990', 'game_z': '2366.699951172', 'angle_rad': '0.639139570', 'sx': '0.869999983', 'sy': '1.070575476', 'sz': '0.836206868', 'threshold_x': '2435.786223450', 'threshold_z': '2370.136225891', 'outward_x': '-0.596505073', 'outward_z': '0.802609306', 'shell_width': '14.476799714', 'shell_depth': '8.562758324', 'ground_storey_height': '4.099233496', 'upper_storey_height': '3.329489729', 'storeys': '2', 'door_width': '1.966199961', 'door_height': '2.935517954', 'door_local_x': '0.000000000', 'door_local_z': '4.281379162', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=85
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
