"""E08338 — Maison-atelier de registres à deux coins de protection et reliure à rail ; invention non canonique, recette métier v77."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v77 import construire_candidat,run
ROW={'origin': 'E08338', 'entrance_id': '108338', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+11', 'plan_x': '-1765.280000000', 'plan_z': '3104.120000000', 'game_x': '1068.719970703', 'game_y': '0.245519996', 'game_z': '2886.120117188', 'angle_rad': '-2.464579422', 'sx': '0.845000025', 'sy': '1.066004872', 'sz': '1.093103448', 'threshold_x': '1072.226116333', 'threshold_z': '2881.757792358', 'outward_x': '0.626467793', 'outward_z': '-0.779447307', 'shell_width': '14.060800418', 'shell_depth': '11.193379310', 'ground_storey_height': '3.828023497', 'upper_storey_height': '3.315275153', 'storeys': '3', 'door_width': '1.909700057', 'door_height': '2.922985360', 'door_local_x': '0.000000000', 'door_local_z': '5.596689655', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=225
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
