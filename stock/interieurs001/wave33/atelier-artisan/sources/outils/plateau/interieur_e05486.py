"""E05486 — Maison-atelier de montage de petits coffrets à tablette haute ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E05486', 'entrance_id': '105486', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+06_+09', 'plan_x': '-1272.630000000', 'plan_z': '2611.530000000', 'game_x': '1561.369995117', 'game_y': '0.855879962', 'game_z': '2393.530029297', 'angle_rad': '0.028099802', 'sx': '1.265000006', 'sy': '0.932093441', 'sz': '0.887068941', 'threshold_x': '1561.242388430', 'threshold_z': '2398.070029297', 'outward_x': '-0.028096104', 'outward_z': '0.999605227', 'shell_width': '21.049600106', 'shell_depth': '9.083585959', 'ground_storey_height': '3.568985787', 'upper_storey_height': '2.898810603', 'storeys': '2', 'door_width': '2.858900014', 'door_height': '2.555800217', 'door_local_x': '0.000000000', 'door_local_z': '4.541792979', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=76
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
