"""E05406 — Maison-atelier de montage de petits supports à deux crochets ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E05406', 'entrance_id': '105406', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+09', 'plan_x': '-673.470000000', 'plan_z': '2598.620000000', 'game_x': '2160.530029297', 'game_y': '0.870000005', 'game_z': '2380.620117188', 'angle_rad': '-2.753431410', 'sx': '1.269999954', 'sy': '1.132877469', 'sz': '1.060344802', 'threshold_x': '2162.584822540', 'threshold_z': '2375.595031128', 'outward_x': '0.378487091', 'outward_z': '-0.925606570', 'shell_width': '21.132799233', 'shell_depth': '10.857930775', 'ground_storey_height': '4.068162991', 'upper_storey_height': '3.523248929', 'storeys': '3', 'door_width': '2.870199896', 'door_height': '3.106350020', 'door_local_x': '0.000000000', 'door_local_z': '5.428965388', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=104
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
