"""E06098 — Pichets à becs des campagnes ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E06098', 'entrance_id': '106098', 'model': 'Rue3', 'bank': 'ville', 'role_hint': 'Poterie', 'roof': 'pale', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+09', 'plan_x': '717.730000000', 'plan_z': '2710.810000000', 'game_x': '3551.729980469', 'game_y': '0.729999959', 'game_z': '2492.810058594', 'angle_rad': '-0.537735973', 'sx': '1.037777769', 'sy': '1.078273058', 'sz': '1.240517199', 'threshold_x': '3554.983146362', 'threshold_z': '2498.265130005', 'outward_x': '0.512192800', 'outward_z': '0.858870500', 'shell_width': '17.268622084', 'shell_depth': '12.702896116', 'ground_storey_height': '4.156742638', 'upper_storey_height': '3.353429210', 'storeys': '3', 'door_width': '1.928191096', 'door_height': '2.877910792', 'door_local_x': '0.000000000', 'door_local_z': '6.351448058', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=139
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
