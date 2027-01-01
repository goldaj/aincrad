"""E05835 — Maison-atelier de montage de bougeoirs à piètement à trois doigts ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E05835', 'entrance_id': '105835', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+09', 'plan_x': '-1461.010000000', 'plan_z': '2668.470000000', 'game_x': '1372.989990234', 'game_y': '0.779999971', 'game_z': '2450.469970703', 'angle_rad': '-2.793574011', 'sx': '1.032777792', 'sy': '1.088562727', 'sz': '1.105172446', 'threshold_x': '1374.919736023', 'threshold_z': '2445.150712280', 'outward_x': '0.341035903', 'outward_z': '-0.940050272', 'shell_width': '17.185422466', 'shell_depth': '11.316965844', 'ground_storey_height': '3.909028753', 'upper_storey_height': '3.385430081', 'storeys': '3', 'door_width': '2.334077811', 'door_height': '2.984838997', 'door_local_x': '0.000000000', 'door_local_z': '5.658482922', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=70
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
