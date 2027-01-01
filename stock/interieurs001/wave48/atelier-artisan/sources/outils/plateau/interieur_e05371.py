"""E05371 — Maison-atelier de fabrication des petits coffrets à compartiments pour bijoux ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E05371', 'entrance_id': '105371', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+09', 'plan_x': '-935.350000000', 'plan_z': '2592.250000000', 'game_x': '1898.650024414', 'game_y': '0.879999995', 'game_z': '2374.250000000', 'angle_rad': '2.392846424', 'sx': '1.072222223', 'sy': '1.108357549', 'sz': '0.899137967', 'threshold_x': '1895.516267090', 'threshold_z': '2370.877675476', 'outward_x': '-0.680720855', 'outward_z': '-0.732542912', 'shell_width': '17.841777795', 'shell_depth': '9.207172783', 'ground_storey_height': '3.980111957', 'upper_storey_height': '3.446991976', 'storeys': '3', 'door_width': '2.423222225', 'door_height': '3.039116399', 'door_local_x': '0.000000000', 'door_local_z': '4.603586391', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=47
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
