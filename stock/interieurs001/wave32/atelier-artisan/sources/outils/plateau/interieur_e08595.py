"""E08595 — Maison-atelier de montage de petites housses à rabat décoratif ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E08595', 'entrance_id': '108595', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+11', 'plan_x': '677.970000000', 'plan_z': '3145.460000000', 'game_x': '3511.969970703', 'game_y': '0.190159991', 'game_z': '2927.459960938', 'angle_rad': '2.966187071', 'sx': '0.885000023', 'sy': '0.971056461', 'sz': '1.045689599', 'threshold_x': '3511.035669479', 'threshold_z': '2922.188181763', 'outward_x': '-0.174507511', 'outward_z': '-0.984655843', 'shell_width': '14.726400376', 'shell_depth': '10.707861494', 'ground_storey_height': '3.487063753', 'upper_storey_height': '3.019985595', 'storeys': '3', 'door_width': '2.000100051', 'door_height': '2.662636817', 'door_local_x': '0.000000000', 'door_local_z': '5.353930747', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=301
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
