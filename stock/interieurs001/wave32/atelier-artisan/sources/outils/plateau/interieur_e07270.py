"""E07270 — Maison-atelier de préparation des pots à feuilles rondes ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E07270', 'entrance_id': '107270', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+10', 'plan_x': '-1534.610000000', 'plan_z': '2911.390000000', 'game_x': '1299.390014648', 'game_y': '0.479999989', 'game_z': '2693.389892578', 'angle_rad': '0.357443445', 'sx': '1.193888843', 'sy': '1.047989249', 'sz': '0.878448258', 'threshold_x': '1297.816373291', 'threshold_z': '2697.603270569', 'outward_x': '-0.349880413', 'outward_z': '0.936794373', 'shell_width': '19.866310343', 'shell_depth': '8.995310159', 'ground_storey_height': '3.916335824', 'upper_storey_height': '3.259246565', 'storeys': '3', 'door_width': '2.698188785', 'door_height': '2.873586521', 'door_local_x': '0.000000000', 'door_local_z': '4.497655080', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=268
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
