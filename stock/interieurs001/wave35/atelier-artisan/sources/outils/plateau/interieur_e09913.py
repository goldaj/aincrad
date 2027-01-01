"""E09913 — Maison-atelier de montage des plateaux de repas avec deux bols ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E09913', 'entrance_id': '109913', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+09_+12', 'plan_x': '-279.810000000', 'plan_z': '3341.670000000', 'game_x': '2554.189941406', 'game_y': '-0.049999997', 'game_z': '3123.669921875', 'angle_rad': '0.309970470', 'sx': '0.728888904', 'sy': '1.044301391', 'sz': '1.015517229', 'threshold_x': '2552.603950958', 'threshold_z': '3128.621577759', 'outward_x': '-0.305030514', 'outward_z': '0.952342578', 'shell_width': '12.128711364', 'shell_depth': '10.398896421', 'ground_storey_height': '3.902554297', 'upper_storey_height': '3.247777325', 'storeys': '3', 'door_width': '1.647288923', 'door_height': '2.863474413', 'door_local_x': '0.000000000', 'door_local_z': '5.199448210', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=338
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
