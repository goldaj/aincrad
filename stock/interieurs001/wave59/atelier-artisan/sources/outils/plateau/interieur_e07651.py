"""E07651 — Maison-atelier de paquets à triple cachet ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E07651', 'entrance_id': '107651', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+10', 'plan_x': '1372.090000000', 'plan_z': '2975.140000000', 'game_x': '4206.089843750', 'game_y': '0.401439965', 'game_z': '2757.139892578', 'angle_rad': '-0.275412955', 'sx': '0.790555540', 'sy': '1.115143895', 'sz': '0.945689666', 'threshold_x': '4207.406579590', 'threshold_z': '2761.799345703', 'outward_x': '0.271944352', 'outward_z': '0.962312979', 'shell_width': '13.154844191', 'shell_depth': '9.683862183', 'ground_storey_height': '4.167292736', 'upper_storey_height': '3.468097514', 'storeys': '3', 'door_width': '1.786655521', 'door_height': '3.057724560', 'door_local_x': '0.000000000', 'door_local_z': '4.841931092', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=228
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
