"""E05847 — Atelier des boutons métalliques décoratifs ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E05847', 'entrance_id': '105847', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+09', 'plan_x': '1483.580000000', 'plan_z': '2670.070000000', 'game_x': '4317.580078125', 'game_y': '0.779999971', 'game_z': '2452.070068359', 'angle_rad': '-0.149749255', 'sx': '0.728333310', 'sy': '1.093978882', 'sz': '1.123275899', 'threshold_x': '4318.438096619', 'threshold_z': '2457.756876831', 'outward_x': '0.149190199', 'outward_z': '0.988808518', 'shell_width': '12.119466275', 'shell_depth': '11.502345209', 'ground_storey_height': '4.188845139', 'upper_storey_height': '3.402274323', 'storeys': '2', 'door_width': '1.646033280', 'door_height': '2.999690094', 'door_local_x': '0.000000000', 'door_local_z': '5.751172605', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=82
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
