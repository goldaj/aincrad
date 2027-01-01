"""E07363 — Maison-atelier de montage des petits carnets à page marquée ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E07363', 'entrance_id': '107363', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+01_+10', 'plan_x': '-2430.900000000', 'plan_z': '2926.240000000', 'game_x': '403.100006104', 'game_y': '0.459999979', 'game_z': '2708.239990234', 'angle_rad': '-2.814168888', 'sx': '0.932222210', 'sy': '1.004163384', 'sz': '1.150862117', 'threshold_x': '404.995034180', 'threshold_z': '2702.660616455', 'outward_x': '0.321604729', 'outward_z': '-0.946874014', 'shell_width': '15.512177582', 'shell_depth': '11.784828073', 'ground_storey_height': '3.844941599', 'upper_storey_height': '3.122948126', 'storeys': '2', 'door_width': '2.106822196', 'door_height': '2.753416000', 'door_local_x': '0.000000000', 'door_local_z': '5.892414037', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=220
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
