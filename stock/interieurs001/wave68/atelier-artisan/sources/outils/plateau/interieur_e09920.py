"""E09920 — Maison-atelier de plateaux de collation avec coupe et pomme ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E09920', 'entrance_id': '109920', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+12', 'plan_x': '904.780000000', 'plan_z': '3342.420000000', 'game_x': '3738.780029297', 'game_y': '-0.049999997', 'game_z': '3124.419921875', 'angle_rad': '-0.508763483', 'sx': '1.414999992', 'sy': '1.106139541', 'sz': '0.999137930', 'threshold_x': '3741.271819611', 'threshold_z': '3128.887606201', 'outward_x': '0.487097711', 'outward_z': '0.873347480', 'shell_width': '23.545599865', 'shell_depth': '10.231172407', 'ground_storey_height': '4.133643463', 'upper_storey_height': '3.440093971', 'storeys': '3', 'door_width': '3.197899982', 'door_height': '3.033034621', 'door_local_x': '0.000000000', 'door_local_z': '5.115586204', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=334
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
