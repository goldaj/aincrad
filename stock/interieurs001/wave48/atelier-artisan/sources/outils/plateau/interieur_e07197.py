"""E07197 — Maison-atelier de montage des cadres de broderie à anneau incliné ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E07197', 'entrance_id': '107197', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+10', 'plan_x': '2471.820000000', 'plan_z': '2897.410000000', 'game_x': '5305.819824219', 'game_y': '0.500000000', 'game_z': '2679.409912109', 'angle_rad': '0.219213353', 'sx': '1.301111122', 'sy': '1.046789527', 'sz': '1.146551667', 'threshold_x': '5304.543248062', 'threshold_z': '2685.139772339', 'outward_x': '-0.217461869', 'outward_z': '0.976068817', 'shell_width': '21.650489066', 'shell_depth': '11.740689065', 'ground_storey_height': '3.911852462', 'upper_storey_height': '3.255515429', 'storeys': '3', 'door_width': '2.940511135', 'door_height': '2.870296883', 'door_local_x': '0.000000000', 'door_local_z': '5.870344533', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=129
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
