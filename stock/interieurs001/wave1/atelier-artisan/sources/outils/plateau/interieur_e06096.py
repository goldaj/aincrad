"""E06096 — Parfums du seuil ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E06096', 'entrance_id': '106096', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+09', 'plan_x': '-1318.810000000', 'plan_z': '2710.110000000', 'game_x': '1515.189941406', 'game_y': '0.729999959', 'game_z': '2492.110107422', 'angle_rad': '0.425685810', 'sx': '1.134444465', 'sy': '1.017825127', 'sz': '0.909482735', 'threshold_x': '1513.267039490', 'threshold_z': '2496.351088562', 'outward_x': '-0.412945484', 'outward_z': '0.910755745', 'shell_width': '18.877155894', 'shell_depth': '9.313103202', 'ground_storey_height': '3.655010030', 'upper_storey_height': '3.165436144', 'storeys': '3', 'door_width': '2.563844490', 'door_height': '2.790876497', 'door_local_x': '0.000000000', 'door_local_z': '4.656551601', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=170
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
