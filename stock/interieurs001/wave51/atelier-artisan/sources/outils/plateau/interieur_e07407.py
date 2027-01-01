"""E07407 — Maison-atelier de cadres pour semis à casiers en losange ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E07407', 'entrance_id': '107407', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+10', 'plan_x': '1148.960000000', 'plan_z': '2933.170000000', 'game_x': '3982.959960938', 'game_y': '0.459319979', 'game_z': '2715.169921875', 'angle_rad': '-0.127234501', 'sx': '1.322777807', 'sy': '1.017206430', 'sz': '1.009482794', 'threshold_x': '3983.615806122', 'threshold_z': '2720.296694336', 'outward_x': '0.126891487', 'outward_z': '0.991916605', 'shell_width': '22.011022706', 'shell_depth': '10.337103806', 'ground_storey_height': '3.652788292', 'upper_storey_height': '3.163511999', 'storeys': '3', 'door_width': '2.989477844', 'door_height': '2.789180032', 'door_local_x': '0.000000000', 'door_local_z': '5.168551903', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=222
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
