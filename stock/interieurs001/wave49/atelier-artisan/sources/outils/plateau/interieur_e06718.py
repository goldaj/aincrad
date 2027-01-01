"""E06718 — Maison-atelier de couture des pochettes à double boucle de fil ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E06718', 'entrance_id': '106718', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+05_+10', 'plan_x': '-1496.300000000', 'plan_z': '2812.210000000', 'game_x': '1337.699951172', 'game_y': '0.610000014', 'game_z': '2594.209960938', 'angle_rad': '0.342608141', 'sx': '0.797222220', 'sy': '1.019204617', 'sz': '1.181896585', 'threshold_x': '1335.667044983', 'threshold_z': '2599.909579468', 'outward_x': '-0.335944792', 'outward_z': '0.941881679', 'shell_width': '13.265777748', 'shell_depth': '12.102621032', 'ground_storey_height': '3.808767652', 'upper_storey_height': '3.169726357', 'storeys': '3', 'door_width': '1.801722218', 'door_height': '2.794659059', 'door_local_x': '0.000000000', 'door_local_z': '6.051310516', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=124
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
