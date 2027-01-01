"""E08371 — Maison-atelier de préparation des petits pains à quatre graines ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E08371', 'entrance_id': '108371', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+11', 'plan_x': '781.900000000', 'plan_z': '3108.770000000', 'game_x': '3615.899902344', 'game_y': '0.239999995', 'game_z': '2890.770019531', 'angle_rad': '2.951002693', 'sx': '0.883888870', 'sy': '0.992178857', 'sz': '1.076724118', 'threshold_x': '3614.855562210', 'threshold_z': '2885.357014771', 'outward_x': '-0.189438206', 'outward_z': '-0.981892645', 'shell_width': '14.707910795', 'shell_depth': '11.025654966', 'ground_storey_height': '3.999472974', 'upper_storey_height': '3.085676246', 'storeys': '2', 'door_width': '1.997588846', 'door_height': '2.720554427', 'door_local_x': '0.000000000', 'door_local_z': '5.512827483', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=227
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
