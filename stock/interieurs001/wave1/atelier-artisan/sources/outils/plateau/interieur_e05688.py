"""E05688 — Fleurs de la rosée ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E05688', 'entrance_id': '105688', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+19_+09', 'plan_x': '2134.340000000', 'plan_z': '2644.770000000', 'game_x': '4968.339843750', 'game_y': '0.812919974', 'game_z': '2426.770019531', 'angle_rad': '-2.855882248', 'sx': '1.192777771', 'sy': '0.990429580', 'sz': '0.862931061', 'threshold_x': '4969.585067291', 'threshold_z': '2422.530919189', 'outward_x': '0.281839129', 'outward_z': '-0.959461675', 'shell_width': '19.847822108', 'shell_depth': '8.836414064', 'ground_storey_height': '3.992421638', 'upper_storey_height': '3.080235994', 'storeys': '2', 'door_width': '2.695677762', 'door_height': '2.715757909', 'door_local_x': '0.000000000', 'door_local_z': '4.418207032', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=117
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
