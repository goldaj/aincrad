"""E05517 — Maison-atelier de supports pour lampes à double bras en U ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E05517', 'entrance_id': '105517', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+09', 'plan_x': '-2042.030000000', 'plan_z': '2616.080000000', 'game_x': '791.969970703', 'game_y': '0.847679973', 'game_z': '2398.080078125', 'angle_rad': '-0.235619445', 'sx': '0.872222225', 'sy': '1.107895017', 'sz': '1.087931084', 'threshold_x': '793.270309753', 'threshold_z': '2403.496380005', 'outward_x': '0.233445360', 'outward_z': '0.972369921', 'shell_width': '14.513777826', 'shell_depth': '11.140414301', 'ground_storey_height': '3.978451005', 'upper_storey_height': '3.445553502', 'storeys': '3', 'door_width': '1.971222229', 'door_height': '3.037848136', 'door_local_x': '0.000000000', 'door_local_z': '5.570207151', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=118
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
