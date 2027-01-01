"""E05861 — Maison-atelier de montage des petits chevalets de vase ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E05861', 'entrance_id': '105861', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+09', 'plan_x': '1314.740000000', 'plan_z': '2672.450000000', 'game_x': '4148.740234375', 'game_y': '0.779999971', 'game_z': '2454.449951172', 'angle_rad': '-0.108559484', 'sx': '1.060555503', 'sy': '1.071863294', 'sz': '1.136206888', 'threshold_x': '4149.370526314', 'threshold_z': '2460.233084717', 'outward_x': '0.108346377', 'outward_z': '0.994113204', 'shell_width': '17.647643569', 'shell_depth': '11.634758532', 'ground_storey_height': '3.849061087', 'upper_storey_height': '3.333494843', 'storeys': '3', 'door_width': '2.396855437', 'door_height': '2.939049151', 'door_local_x': '0.000000000', 'door_local_z': '5.817379266', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=85
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
