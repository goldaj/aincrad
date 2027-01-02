"""E09596 — Maison-atelier de maquettes de passerelles à deux arches inégales ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E09596', 'entrance_id': '109596', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+12', 'plan_x': '-1351.350000000', 'plan_z': '3292.370000000', 'game_x': '1482.650024414', 'game_y': '0.010000000', 'game_z': '3074.370117188', 'angle_rad': '-0.281347077', 'sx': '0.872777795', 'sy': '1.102277994', 'sz': '0.824137908', 'threshold_x': '1483.821592560', 'threshold_z': '3078.423798828', 'outward_x': '0.277650013', 'outward_z': '0.960682294', 'shell_width': '14.523022502', 'shell_depth': '8.439172178', 'ground_storey_height': '3.958280277', 'upper_storey_height': '3.428084562', 'storeys': '3', 'door_width': '1.972477816', 'door_height': '3.022446260', 'door_local_x': '0.000000000', 'door_local_z': '4.219586089', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=409
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
