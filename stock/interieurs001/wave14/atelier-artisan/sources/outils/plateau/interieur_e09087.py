"""E09087 — Atelier des figurines de hérissons en bois ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E09087', 'entrance_id': '109087', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+11', 'plan_x': '2044.090000000', 'plan_z': '3221.230000000', 'game_x': '4878.089843750', 'game_y': '0.099999994', 'game_z': '3003.229980469', 'angle_rad': '-0.420624329', 'sx': '1.218888926', 'sy': '1.033056617', 'sz': '0.850000012', 'threshold_x': '4879.866897888', 'threshold_z': '3007.202634888', 'outward_x': '0.408330441', 'outward_z': '0.912834186', 'shell_width': '20.282311729', 'shell_depth': '8.704000125', 'ground_storey_height': '3.860532577', 'upper_storey_height': '3.212806078', 'storeys': '3', 'door_width': '2.754688973', 'door_height': '2.832641243', 'door_local_x': '0.000000000', 'door_local_z': '4.352000062', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=330
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
