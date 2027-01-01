"""E09489 — Maison-atelier de montage de boîtes à couture à rangement latéral ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E09489', 'entrance_id': '109489', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+11', 'plan_x': '-1799.670000000', 'plan_z': '3276.600000000', 'game_x': '1034.329956055', 'game_y': '0.025599999', 'game_z': '3058.600097656', 'angle_rad': '2.610663490', 'sx': '0.710000019', 'sy': '0.996765971', 'sz': '0.855172398', 'threshold_x': '1032.112977905', 'threshold_z': '3054.824370117', 'outward_x': '-0.506334812', 'outward_z': '-0.862336975', 'shell_width': '11.814400318', 'shell_depth': '8.756965357', 'ground_storey_height': '3.816616904', 'upper_storey_height': '3.099942170', 'storeys': '2', 'door_width': '1.604600043', 'door_height': '2.733132293', 'door_local_x': '0.000000000', 'door_local_z': '4.378482678', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=377
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
