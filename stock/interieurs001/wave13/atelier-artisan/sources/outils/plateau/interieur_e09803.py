"""E09803 — Atelier des repose-pieds en osier ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E09803', 'entrance_id': '109803', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+17_+12', 'plan_x': '1682.130000000', 'plan_z': '3323.190000000', 'game_x': '4516.129882812', 'game_y': '-0.029999999', 'game_z': '3105.189941406', 'angle_rad': '0.405090911', 'sx': '0.814444439', 'sy': '1.098091006', 'sz': '0.939655195', 'threshold_x': '4514.233842926', 'threshold_z': '3109.611602478', 'outward_x': '-0.394102316', 'outward_z': '0.919066573', 'shell_width': '13.552355469', 'shell_depth': '9.622069192', 'ground_storey_height': '3.943244804', 'upper_storey_height': '3.415063030', 'storeys': '3', 'door_width': '1.840644433', 'door_height': '3.010965539', 'door_local_x': '0.000000000', 'door_local_z': '4.811034596', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=314
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
