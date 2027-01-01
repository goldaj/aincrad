"""E09377 — Maison-atelier de boîtes à laine et petit étui à barrettes ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E09377', 'entrance_id': '109377', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+11', 'plan_x': '2303.990000000', 'plan_z': '3261.980000000', 'game_x': '5137.990234375', 'game_y': '0.049999997', 'game_z': '3043.979980469', 'angle_rad': '2.721840950', 'sx': '1.167777753', 'sy': '1.088142514', 'sz': '1.191379273', 'threshold_x': '5135.504335022', 'threshold_z': '3038.409646606', 'outward_x': '-0.407533723', 'outward_z': '-0.913190158', 'shell_width': '19.431821811', 'shell_depth': '12.199723756', 'ground_storey_height': '3.907519769', 'upper_storey_height': '3.384123219', 'storeys': '3', 'door_width': '2.639177722', 'door_height': '2.983686774', 'door_local_x': '0.000000000', 'door_local_z': '6.099861878', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=351
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
