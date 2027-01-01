"""E05240 — Maison-atelier de montage de petites boîtes à séparation oblique ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E05240', 'entrance_id': '105240', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+10_+09', 'plan_x': '-200.530000000', 'plan_z': '2571.640000000', 'game_x': '2633.469970703', 'game_y': '0.905439973', 'game_z': '2353.639892578', 'angle_rad': '-2.462659559', 'sx': '1.404999977', 'sy': '1.066830635', 'sz': '1.151724126', 'threshold_x': '2637.172960510', 'threshold_z': '2349.050726929', 'outward_x': '0.627963070', 'outward_z': '-0.778243139', 'shell_width': '23.379199614', 'shell_depth': '11.793655052', 'ground_storey_height': '3.830988811', 'upper_storey_height': '3.317843275', 'storeys': '3', 'door_width': '3.175299948', 'door_height': '2.925249601', 'door_local_x': '0.000000000', 'door_local_z': '5.896827526', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=24
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
