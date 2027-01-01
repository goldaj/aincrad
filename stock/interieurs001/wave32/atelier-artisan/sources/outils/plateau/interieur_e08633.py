"""E08633 — Maison-atelier de montage de petites boîtes de cuir à anneau ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E08633', 'entrance_id': '108633', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+11', 'plan_x': '-954.910000000', 'plan_z': '3151.120000000', 'game_x': '1879.089965820', 'game_y': '0.187519997', 'game_z': '2933.120117188', 'angle_rad': '-2.610314429', 'sx': '1.426666629', 'sy': '0.979770541', 'sz': '0.893103467', 'threshold_x': '1881.406654053', 'threshold_z': '2929.177726135', 'outward_x': '0.506635789', 'outward_z': '-0.862160181', 'shell_width': '23.739732712', 'shell_depth': '9.145379506', 'ground_storey_height': '3.661402512', 'upper_storey_height': '3.047086383', 'storeys': '3', 'door_width': '3.224266582', 'door_height': '2.686530824', 'door_local_x': '0.000000000', 'door_local_z': '4.572689753', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=253
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
