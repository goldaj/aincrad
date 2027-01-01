"""E07953 — Maison-atelier de petits supports pour pots à pied croisé ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E07953', 'entrance_id': '107953', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+20_+10', 'plan_x': '2332.580000000', 'plan_z': '3033.300000000', 'game_x': '5166.580078125', 'game_y': '0.328799993', 'game_z': '2815.300048828', 'angle_rad': '0.629016642', 'sx': '1.119999998', 'sy': '1.045632601', 'sz': '1.136206901', 'threshold_x': '5163.157423401', 'threshold_z': '2820.004019165', 'outward_x': '-0.588349893', 'outward_z': '0.808606458', 'shell_width': '18.636799965', 'shell_depth': '11.634758664', 'ground_storey_height': '4.003727228', 'upper_storey_height': '3.251917388', 'storeys': '2', 'door_width': '2.531199995', 'door_height': '2.867124591', 'door_local_x': '0.000000000', 'door_local_z': '5.817379332', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=261
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
