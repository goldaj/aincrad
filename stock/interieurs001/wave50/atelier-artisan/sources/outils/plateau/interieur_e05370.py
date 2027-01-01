"""E05370 — Maison-atelier de fabrication des petites boîtes à pièces de mosaïque ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E05370', 'entrance_id': '105370', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+09', 'plan_x': '-1795.880000000', 'plan_z': '2592.210000000', 'game_x': '1038.119995117', 'game_y': '0.879999995', 'game_z': '2374.209960938', 'angle_rad': '-2.512052403', 'sx': '1.165555563', 'sy': '1.119455814', 'sz': '1.212931018', 'threshold_x': '1041.776398621', 'threshold_z': '2369.190261536', 'outward_x': '0.588773206', 'outward_z': '-0.808298282', 'shell_width': '19.394844564', 'shell_depth': '12.420413627', 'ground_storey_height': '4.019965829', 'upper_storey_height': '3.481507583', 'storeys': '3', 'door_width': '2.634155572', 'door_height': '3.069547843', 'door_local_x': '0.000000000', 'door_local_z': '6.210206813', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=46
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
