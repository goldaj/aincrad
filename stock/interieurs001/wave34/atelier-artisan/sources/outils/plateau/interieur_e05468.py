"""E05468 — Maison-atelier de tournage de porte-plumes à double godet ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E05468', 'entrance_id': '105468', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+09', 'plan_x': '-1742.630000000', 'plan_z': '2608.520000000', 'game_x': '1091.369995117', 'game_y': '0.859999955', 'game_z': '2390.520019531', 'angle_rad': '-2.537883240', 'sx': '1.218888853', 'sy': '1.123264194', 'sz': '0.868103448', 'threshold_x': '1093.893245697', 'threshold_z': '2386.860993347', 'outward_x': '0.567700093', 'outward_z': '-0.823235449', 'shell_width': '20.282310514', 'shell_depth': '8.889379304', 'ground_storey_height': '4.197638291', 'upper_storey_height': '3.493351642', 'storeys': '3', 'door_width': '2.754688808', 'door_height': '3.079990419', 'door_local_x': '0.000000000', 'door_local_z': '4.444689652', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=47
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
