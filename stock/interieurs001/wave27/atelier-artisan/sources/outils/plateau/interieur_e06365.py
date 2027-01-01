"""E06365 — Maison-atelier de montage de petites coupelles à double oreille ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E06365', 'entrance_id': '106365', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+09', 'plan_x': '1352.750000000', 'plan_z': '2755.620000000', 'game_x': '4186.750000000', 'game_y': '0.669999957', 'game_z': '2537.620117188', 'angle_rad': '-0.188146489', 'sx': '1.135000006', 'sy': '0.938566148', 'sz': '0.899137950', 'threshold_x': '4187.611047516', 'threshold_z': '2542.142462158', 'outward_x': '0.187038416', 'outward_z': '0.982352600', 'shell_width': '18.886400103', 'shell_depth': '9.207172608', 'ground_storey_height': '3.370391038', 'upper_storey_height': '2.918940721', 'storeys': '3', 'door_width': '2.565100014', 'door_height': '2.573548379', 'door_local_x': '0.000000000', 'door_local_z': '4.603586304', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=137
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
